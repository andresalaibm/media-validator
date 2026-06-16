"""
Media Validator Module
Validates audio files (WAV, MP3) and video files (MOV, MP4) against technical specifications.
Extracts audio from video files for validation.
"""

import os
import json
import subprocess
import struct
import wave
import tempfile
from typing import Dict, Tuple, Optional
from dataclasses import dataclass, asdict


@dataclass
class ValidationResult:
    """Data class to store validation results"""
    file_name: str
    file_type: str  # WAV, MP3, MOV, or MP4
    is_video: bool  # True if source was video file
    duration: float
    channels: int
    channels_pass: bool
    sample_rate: int
    sample_rate_pass: bool
    bit_depth: int
    bit_depth_pass: bool
    integrated_loudness: float
    loudness_pass: bool
    true_peak: float
    true_peak_pass: bool
    true_peak_warning: bool  # Warning if between -1.0 and -0.9
    loudness_range: float
    final_result: str
    error_message: Optional[str] = None


class MediaValidator:
    """
    Main class for validating audio files (WAV, MP3) and video files (MOV, MP4).
    Uses FFmpeg/FFprobe for metadata extraction, audio extraction, and loudness analysis.
    """
    
    # Validation criteria
    REQUIRED_CHANNELS = 2  # Stereo
    REQUIRED_SAMPLE_RATE = 48000  # Hz
    REQUIRED_BIT_DEPTH = 24  # bits
    TARGET_LOUDNESS = -17.0  # LUFS
    LOUDNESS_TOLERANCE = 0.5  # LU
    MAX_TRUE_PEAK = -1.0  # dBTP
    
    def __init__(self, loudness_tolerance: float = 0.5):
        """
        Initialize the validator with configurable tolerance.
        
        Args:
            loudness_tolerance: Tolerance for loudness validation in LU (default: 0.5)
        """
        self.loudness_tolerance = loudness_tolerance
        # Find and store FFmpeg paths
        self.ffmpeg_path, self.ffprobe_path = self._find_ffmpeg_path()
        self._check_ffmpeg_availability()
    
    def _find_ffmpeg_path(self) -> Tuple[str, str]:
        """
        Find FFmpeg and FFprobe executables in common macOS locations.
        
        Returns:
            Tuple of (ffmpeg_path, ffprobe_path)
        
        Raises:
            RuntimeError if FFmpeg is not found
        """
        # Common locations where Homebrew installs FFmpeg
        common_paths = [
            '/opt/homebrew/bin',      # Apple Silicon (M1/M2/M3)
            '/usr/local/bin',         # Intel Mac
            '/usr/bin',               # System default
        ]
        
        # Also check PATH environment variable
        path_dirs = os.environ.get('PATH', '').split(':')
        search_paths = common_paths + path_dirs
        
        ffmpeg_path = None
        ffprobe_path = None
        
        for directory in search_paths:
            if not directory or not os.path.isdir(directory):
                continue
                
            # Check for ffmpeg
            ffmpeg_candidate = os.path.join(directory, 'ffmpeg')
            if os.path.isfile(ffmpeg_candidate) and os.access(ffmpeg_candidate, os.X_OK):
                ffmpeg_path = ffmpeg_candidate
                
            # Check for ffprobe
            ffprobe_candidate = os.path.join(directory, 'ffprobe')
            if os.path.isfile(ffprobe_candidate) and os.access(ffprobe_candidate, os.X_OK):
                ffprobe_path = ffprobe_candidate
                
            # If both found, we're done
            if ffmpeg_path and ffprobe_path:
                break
        
        if not ffmpeg_path or not ffprobe_path:
            raise RuntimeError(
                "FFmpeg not found. Please install FFmpeg:\n"
                "  macOS: brew install ffmpeg\n"
                "  Windows: Download from https://ffmpeg.org/download.html\n\n"
                "Common installation locations checked:\n" +
                "\n".join(f"  - {p}" for p in common_paths)
            )
        
        return ffmpeg_path, ffprobe_path
    
    def _check_ffmpeg_availability(self) -> None:
        """Check if FFmpeg and FFprobe are available and working."""
        try:
            subprocess.run([self.ffmpeg_path, '-version'],
                         capture_output=True,
                         check=True,
                         creationflags=subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0)
        except (subprocess.CalledProcessError, FileNotFoundError) as e:
            raise RuntimeError(f"FFmpeg found at {self.ffmpeg_path} but failed to execute: {e}")
        
        try:
            subprocess.run([self.ffprobe_path, '-version'],
                         capture_output=True,
                         check=True,
                         creationflags=subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0)
        except (subprocess.CalledProcessError, FileNotFoundError) as e:
            raise RuntimeError(f"FFprobe found at {self.ffprobe_path} but failed to execute: {e}")
    
    def _extract_audio_from_video(self, video_path: str) -> str:
        """
        Extract audio from video file to temporary WAV file.
        
        Args:
            video_path: Path to video file (MOV or MP4)
            
        Returns:
            Path to temporary WAV file with extracted audio
        """
        # Create temporary WAV file
        temp_wav = tempfile.NamedTemporaryFile(suffix='.wav', delete=False)
        temp_wav_path = temp_wav.name
        temp_wav.close()
        
        # Extract audio using FFmpeg
        cmd = [
            self.ffmpeg_path,
            '-i', video_path,
            '-vn',  # No video
            '-acodec', 'pcm_s24le',  # 24-bit PCM
            '-ar', '48000',  # 48kHz sample rate
            '-ac', '2',  # Stereo
            '-y',  # Overwrite output file
            temp_wav_path
        ]
        
        result = subprocess.run(cmd, capture_output=True, text=True,
                              creationflags=subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0)
        
        if result.returncode != 0:
            # Clean up temp file on error
            if os.path.exists(temp_wav_path):
                os.unlink(temp_wav_path)
            raise RuntimeError(f"Failed to extract audio from video: {result.stderr}")
        
        return temp_wav_path
    
    def validate_file(self, file_path: str, progress_callback=None) -> ValidationResult:
        """
        Validate an audio or video file against all criteria.
        For video files, extracts audio first then validates.
        
        Args:
            file_path: Path to the media file (WAV, MP3, MOV, or MP4)
            progress_callback: Optional callback function(progress_percent, status_message)
            
        Returns:
            ValidationResult object with all validation details
        """
        temp_audio_path = None
        try:
            # Check if file exists
            if progress_callback:
                progress_callback(5, "Verificando arquivo...")
            if not os.path.exists(file_path):
                raise FileNotFoundError(f"File not found: {file_path}")
            
            # Check file type
            if progress_callback:
                progress_callback(10, "Identificando tipo de arquivo...")
            file_lower = file_path.lower()
            is_video = file_lower.endswith(('.mov', '.mp4'))
            is_audio = file_lower.endswith(('.wav', '.mp3'))
            
            if not (is_video or is_audio):
                raise ValueError("File must be WAV, MP3, MOV, or MP4")
            
            # Determine file type
            if file_lower.endswith('.mp3'):
                file_type = "MP3"
            elif file_lower.endswith('.wav'):
                file_type = "WAV"
            elif file_lower.endswith('.mov'):
                file_type = "MOV"
            else:
                file_type = "MP4"
            
            # Extract audio from video if needed
            if is_video:
                if progress_callback:
                    progress_callback(20, "Extraindo áudio do vídeo...")
                temp_audio_path = self._extract_audio_from_video(file_path)
                analysis_path = temp_audio_path
                if progress_callback:
                    progress_callback(35, "Áudio extraído com sucesso")
            else:
                analysis_path = file_path
                if progress_callback:
                    progress_callback(20, "Arquivo de áudio pronto")
            
            # Extract basic metadata from the analysis file
            if progress_callback:
                progress_callback(40, "Lendo metadados do arquivo...")
            file_name = os.path.basename(file_path)
            duration = self._get_duration(analysis_path)
            
            if progress_callback:
                progress_callback(45, "Analisando canais...")
            channels = self._get_channels(analysis_path)
            
            if progress_callback:
                progress_callback(50, "Verificando taxa de amostragem...")
            sample_rate = self._get_sample_rate(analysis_path)
            
            if progress_callback:
                progress_callback(55, "Verificando profundidade de bits...")
            bit_depth = self._get_bit_depth(analysis_path)
            
            # Validate basic properties
            if progress_callback:
                progress_callback(60, "Validando propriedades básicas...")
            channels_pass = self._validate_channels(channels)
            sample_rate_pass = self._validate_sample_rate(sample_rate)
            # MP3 files don't have meaningful bit depth, so always pass
            bit_depth_pass = True if file_type == "MP3" else self._validate_bit_depth(bit_depth)
            
            # Calculate loudness metrics (this is the longest operation)
            # Pass progress callback to show detailed progress during loudness measurement
            if progress_callback:
                # Create a wrapper callback that maps 0-100% to 65-85% range
                def loudness_progress_callback(percent, message):
                    # Map 0-100% of loudness measurement to 65-85% of overall progress
                    mapped_percent = 65 + (percent * 0.20)
                    progress_callback(int(mapped_percent), message)
                
                loudness_metrics = self._calculate_loudness(analysis_path,
                                                           progress_callback=loudness_progress_callback,
                                                           duration=duration)
            else:
                loudness_metrics = self._calculate_loudness(analysis_path)
            
            integrated_loudness = loudness_metrics['integrated_loudness']
            true_peak = loudness_metrics['true_peak']
            loudness_range = loudness_metrics['loudness_range']
            
            # Validate loudness metrics
            if progress_callback:
                progress_callback(90, "Validando métricas de loudness...")
            loudness_pass = self._validate_loudness(integrated_loudness)
            true_peak_pass, true_peak_warning = self._validate_true_peak(true_peak)
            
            # Determine final result
            if progress_callback:
                progress_callback(95, "Gerando resultado final...")
            # For MP3, bit_depth is not considered in final result
            if file_type == "MP3":
                final_result = "PASS" if all([
                    channels_pass,
                    sample_rate_pass,
                    loudness_pass,
                    true_peak_pass
                ]) else "FAIL"
            else:
                final_result = "PASS" if all([
                    channels_pass,
                    sample_rate_pass,
                    bit_depth_pass,
                    loudness_pass,
                    true_peak_pass
                ]) else "FAIL"
            
            if progress_callback:
                progress_callback(100, "Validação concluída!")
            
            result = ValidationResult(
                file_name=file_name,
                file_type=file_type,
                is_video=is_video,
                duration=duration,
                channels=channels,
                channels_pass=channels_pass,
                sample_rate=sample_rate,
                sample_rate_pass=sample_rate_pass,
                bit_depth=bit_depth,
                bit_depth_pass=bit_depth_pass,
                integrated_loudness=integrated_loudness,
                loudness_pass=loudness_pass,
                true_peak=true_peak,
                true_peak_pass=true_peak_pass,
                true_peak_warning=true_peak_warning,
                loudness_range=loudness_range,
                final_result=final_result
            )
            
            return result
            
        except Exception as e:
            # Try to determine file type even on error
            try:
                file_lower = file_path.lower()
                if file_lower.endswith('.mp3'):
                    error_file_type = "MP3"
                elif file_lower.endswith('.mov'):
                    error_file_type = "MOV"
                elif file_lower.endswith('.mp4'):
                    error_file_type = "MP4"
                else:
                    error_file_type = "WAV"
                error_is_video = file_lower.endswith(('.mov', '.mp4'))
            except:
                error_file_type = "Unknown"
                error_is_video = False
                
            return ValidationResult(
                file_name=os.path.basename(file_path) if os.path.exists(file_path) else "Unknown",
                file_type=error_file_type,
                is_video=error_is_video,
                duration=0.0,
                channels=0,
                channels_pass=False,
                sample_rate=0,
                sample_rate_pass=False,
                bit_depth=0,
                bit_depth_pass=False,
                integrated_loudness=0.0,
                loudness_pass=False,
                true_peak=0.0,
                true_peak_pass=False,
                true_peak_warning=False,
                loudness_range=0.0,
                final_result="FAIL",
                error_message=str(e)
            )
        finally:
            # Clean up temporary audio file if it was created
            if temp_audio_path and os.path.exists(temp_audio_path):
                try:
                    os.unlink(temp_audio_path)
                except:
                    pass  # Ignore cleanup errors
    
    def _get_duration(self, file_path: str) -> float:
        """Get audio duration in seconds using FFprobe."""
        cmd = [
            self.ffprobe_path,
            '-v', 'error',
            '-show_entries', 'format=duration',
            '-of', 'default=noprint_wrappers=1:nokey=1',
            file_path
        ]
        result = subprocess.run(cmd, capture_output=True, text=True, 
                              creationflags=subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0)
        return float(result.stdout.strip())
    
    def _get_channels(self, file_path: str) -> int:
        """Get number of audio channels using FFprobe."""
        cmd = [
            self.ffprobe_path,
            '-v', 'error',
            '-select_streams', 'a:0',
            '-show_entries', 'stream=channels',
            '-of', 'default=noprint_wrappers=1:nokey=1',
            file_path
        ]
        result = subprocess.run(cmd, capture_output=True, text=True,
                              creationflags=subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0)
        return int(result.stdout.strip())
    
    def _get_sample_rate(self, file_path: str) -> int:
        """Get sample rate in Hz using FFprobe."""
        cmd = [
            self.ffprobe_path,
            '-v', 'error',
            '-select_streams', 'a:0',
            '-show_entries', 'stream=sample_rate',
            '-of', 'default=noprint_wrappers=1:nokey=1',
            file_path
        ]
        result = subprocess.run(cmd, capture_output=True, text=True,
                              creationflags=subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0)
        return int(result.stdout.strip())
    
    def _get_bit_depth(self, file_path: str) -> int:
        """
        Get actual bit depth from WAV file header.
        Reads the WAV file directly to ensure accurate bit depth detection.
        """
        try:
            with wave.open(file_path, 'rb') as wav_file:
                # Get sample width in bytes
                sample_width = wav_file.getsampwidth()
                # Convert to bits
                bit_depth = sample_width * 8
                return bit_depth
        except Exception:
            # Fallback to FFprobe if wave module fails
            cmd = [
                self.ffprobe_path,
                '-v', 'error',
                '-select_streams', 'a:0',
                '-show_entries', 'stream=bits_per_raw_sample',
                '-of', 'default=noprint_wrappers=1:nokey=1',
                file_path
            ]
            result = subprocess.run(cmd, capture_output=True, text=True,
                                  creationflags=subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0)
            output = result.stdout.strip()
            if output and output != 'N/A':
                return int(output)
            
            # If bits_per_raw_sample is not available, try bits_per_sample
            cmd = [
                self.ffprobe_path,
                '-v', 'error',
                '-select_streams', 'a:0',
                '-show_entries', 'stream=bits_per_sample',
                '-of', 'default=noprint_wrappers=1:nokey=1',
                file_path
            ]
            result = subprocess.run(cmd, capture_output=True, text=True,
                                  creationflags=subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0)
            return int(result.stdout.strip())
    
    def _calculate_loudness(self, file_path: str, progress_callback=None, duration=None) -> Dict[str, float]:
        """
        Calculate loudness metrics using FFmpeg loudnorm filter.
        Returns integrated loudness (LUFS), true peak (dBTP), and loudness range (LRA).
        
        Args:
            file_path: Path to audio file
            progress_callback: Optional callback(percent, message) for progress updates
            duration: File duration in seconds (for progress estimation)
        """
        import threading
        import time
        
        # Start FFmpeg process
        cmd = [
            self.ffmpeg_path,
            '-i', file_path,
            '-af', 'loudnorm=print_format=json',
            '-f', 'null',
            '-'
        ]
        
        # If we have a progress callback and duration, simulate progress
        if progress_callback and duration:
            # Start FFmpeg in a separate thread
            result_container = {}
            
            def run_ffmpeg():
                result_container['result'] = subprocess.run(
                    cmd, capture_output=True, text=True,
                    creationflags=subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0
                )
            
            ffmpeg_thread = threading.Thread(target=run_ffmpeg)
            ffmpeg_thread.start()
            
            # Simulate progress based on estimated processing time
            # FFmpeg typically processes faster than real-time, estimate 2-5x speed
            estimated_time = duration / 3.0  # Assume 3x real-time speed
            start_time = time.time()
            
            while ffmpeg_thread.is_alive():
                elapsed = time.time() - start_time
                progress = min(95, int((elapsed / estimated_time) * 100))
                progress_callback(progress, f"Analisando loudness... {progress}%")
                time.sleep(0.1)  # Update every 100ms
            
            ffmpeg_thread.join()
            result = result_container['result']
            
            # Final progress update
            progress_callback(100, "Loudness medido com sucesso!")
        else:
            # No progress callback, run normally
            result = subprocess.run(cmd, capture_output=True, text=True,
                                  creationflags=subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0)
        
        # Parse JSON output from stderr
        output = result.stderr
        
        # Extract JSON from output
        json_start = output.rfind('{')
        json_end = output.rfind('}') + 1
        
        if json_start == -1 or json_end == 0:
            raise ValueError("Could not parse loudness data from FFmpeg output")
        
        json_str = output[json_start:json_end]
        loudness_data = json.loads(json_str)
        
        return {
            'integrated_loudness': float(loudness_data['input_i']),
            'true_peak': float(loudness_data['input_tp']),
            'loudness_range': float(loudness_data['input_lra'])
        }
    
    def _validate_channels(self, channels: int) -> bool:
        """Validate that audio has required number of channels (stereo)."""
        return channels == self.REQUIRED_CHANNELS
    
    def _validate_sample_rate(self, sample_rate: int) -> bool:
        """Validate that sample rate matches required value."""
        return sample_rate == self.REQUIRED_SAMPLE_RATE
    
    def _validate_bit_depth(self, bit_depth: int) -> bool:
        """Validate that bit depth is 24-bit PCM."""
        return bit_depth == self.REQUIRED_BIT_DEPTH
    
    def _validate_loudness(self, integrated_loudness: float) -> bool:
        """
        Validate that integrated loudness is within acceptable range.
        Target: -17 LUFS ± tolerance
        """
        min_loudness = self.TARGET_LOUDNESS - self.loudness_tolerance
        max_loudness = self.TARGET_LOUDNESS + self.loudness_tolerance
        return min_loudness <= integrated_loudness <= max_loudness
    
    def _validate_true_peak(self, true_peak: float) -> tuple[bool, bool]:
        """
        Validate that true peak is below maximum threshold.
        Accepts up to -0.9 dBTP with warning for borderline cases.
        Returns: (pass, warning)
        - pass: True if <= -0.9 dBTP (accepts up to -0.9)
        - warning: True if >= -0.95 and <= -0.9 dBTP (borderline, show yellow warning)
        """
        # Accept up to -0.9 dBTP
        passed = true_peak <= -0.9
        # Warning only if between -0.95 and -0.9 (borderline zone)
        warning = (-0.95 <= true_peak <= -0.9) if passed else False
        return passed, warning
    
    def format_report(self, result: ValidationResult) -> str:
        """
        Format validation result as a human-readable report.
        
        Args:
            result: ValidationResult object
            
        Returns:
            Formatted string report
        """
        if result.error_message:
            return f"ERROR: {result.error_message}"
        
        video_note = " (audio extracted from video)" if result.is_video else ""
        report = f"""
File: {result.file_name}
Type: {result.file_type}{video_note}
Duration: {result.duration:.2f} seconds

Channels: {'PASS' if result.channels_pass else 'FAIL'} ({result.channels} {'channel' if result.channels == 1 else 'channels'})
Sample Rate: {'PASS' if result.sample_rate_pass else 'FAIL'} ({result.sample_rate} Hz)
Bit Depth: {'PASS' if result.bit_depth_pass else 'FAIL'} ({result.bit_depth}-bit)
Integrated Loudness: {'PASS' if result.loudness_pass else 'FAIL'} ({result.integrated_loudness:.1f} LUFS)
True Peak: {'PASS' if result.true_peak_pass else 'FAIL'} ({result.true_peak:.1f} dBTP)
Loudness Range: {result.loudness_range:.1f} LU

FINAL RESULT: {result.final_result}
"""
        return report.strip()
    
    def export_to_dict(self, result: ValidationResult) -> dict:
        """Export validation result to dictionary format."""
        return asdict(result)
    
    def export_to_json(self, result: ValidationResult, file_path: str) -> None:
        """
        Export validation result to JSON file.
        
        Args:
            result: ValidationResult object
            file_path: Path where JSON file will be saved
        """
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(self.export_to_dict(result), f, indent=2)

# Made with Bob
