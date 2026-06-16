#!/usr/bin/env python3
"""
WAV Audio Validator - Batch Processor
Automatically processes all WAV files from 'input' folder and saves logs to 'output' folder.

Usage:
    python batch_validator.py
"""

import os
import sys
from pathlib import Path
from datetime import datetime
from audio_validator import AudioValidator


def print_separator(char="=", length=70):
    """Print a separator line."""
    print(char * length)


def print_result_terminal(result):
    """Print validation result to terminal."""
    print()
    print_separator()
    print(f"📁 FILE: {result.file_name}")
    print(f"📄 TYPE: {result.file_type}")
    print_separator()
    
    if result.error_message:
        print(f"❌ ERROR: {result.error_message}")
        print_separator()
        return
    
    print(f"⏱️  Duration: {result.duration:.2f} seconds")
    print()
    
    # Validation results
    status = "✅ PASS" if result.channels_pass else "❌ FAIL"
    print(f"Channels:            {status} ({result.channels} {'channel' if result.channels == 1 else 'channels'})")
    
    status = "✅ PASS" if result.sample_rate_pass else "❌ FAIL"
    print(f"Sample Rate:         {status} ({result.sample_rate} Hz)")
    
    status = "✅ PASS" if result.bit_depth_pass else "❌ FAIL"
    print(f"Bit Depth:           {status} ({result.bit_depth}-bit)")
    
    status = "✅ PASS" if result.loudness_pass else "❌ FAIL"
    print(f"Integrated Loudness: {status} ({result.integrated_loudness:.1f} LUFS)")
    
    # True Peak with warning indicator
    if result.true_peak_pass:
        if result.true_peak_warning:
            status = "⚠️  PASS (WARNING)"
            print(f"True Peak:           {status} ({result.true_peak:.1f} dBTP) - Borderline!")
        else:
            status = "✅ PASS"
            print(f"True Peak:           {status} ({result.true_peak:.1f} dBTP)")
    else:
        status = "❌ FAIL"
        print(f"True Peak:           {status} ({result.true_peak:.1f} dBTP)")
    
    print(f"Loudness Range:      {result.loudness_range:.1f} LU")
    print()
    
    # Final result
    if result.final_result == "PASS":
        print("🎉 RESULT: ✅ PASS")
    else:
        print("⚠️  RESULT: ❌ FAIL")
    
    print_separator()


def write_log_file(result, log_path):
    """Write detailed log to file."""
    with open(log_path, 'w', encoding='utf-8') as f:
        f.write("=" * 70 + "\n")
        f.write("WAV AUDIO VALIDATOR - VALIDATION REPORT\n")
        f.write("=" * 70 + "\n")
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("=" * 70 + "\n\n")
        
        f.write(f"File: {result.file_name}\n")
        f.write(f"Type: {result.file_type}\n")
        
        if result.error_message:
            f.write(f"\nERROR: {result.error_message}\n")
            f.write("\n" + "=" * 70 + "\n")
            f.write("FINAL RESULT: FAIL (ERROR)\n")
            f.write("=" * 70 + "\n")
            return
        
        f.write(f"Duration: {result.duration:.2f} seconds\n\n")
        
        f.write("VALIDATION RESULTS:\n")
        f.write("-" * 70 + "\n")
        
        # Channels
        status = "PASS" if result.channels_pass else "FAIL"
        f.write(f"Channels:            {status} ({result.channels} {'channel' if result.channels == 1 else 'channels'})\n")
        
        # Sample Rate
        status = "PASS" if result.sample_rate_pass else "FAIL"
        f.write(f"Sample Rate:         {status} ({result.sample_rate} Hz)\n")
        
        # Bit Depth
        status = "PASS" if result.bit_depth_pass else "FAIL"
        f.write(f"Bit Depth:           {status} ({result.bit_depth}-bit)\n")
        
        # Integrated Loudness
        status = "PASS" if result.loudness_pass else "FAIL"
        f.write(f"Integrated Loudness: {status} ({result.integrated_loudness:.1f} LUFS)\n")
        
        # True Peak with warning
        if result.true_peak_pass:
            if result.true_peak_warning:
                status = "PASS (WARNING - Borderline)"
            else:
                status = "PASS"
        else:
            status = "FAIL"
        f.write(f"True Peak:           {status} ({result.true_peak:.1f} dBTP)\n")
        if result.true_peak_warning:
            f.write(f"                     ⚠️  WARNING: True Peak is between -1.0 and -0.9 dBTP (borderline)\n")
        
        # Loudness Range
        f.write(f"Loudness Range:      {result.loudness_range:.1f} LU (informational)\n")
        
        f.write("-" * 70 + "\n\n")
        
        # Final result
        f.write("=" * 70 + "\n")
        f.write(f"FINAL RESULT: {result.final_result}\n")
        f.write("=" * 70 + "\n\n")
        
        # Validation criteria reference
        f.write("VALIDATION CRITERIA:\n")
        f.write("-" * 70 + "\n")
        f.write("Channels:            Stereo (2 channels)\n")
        f.write("Sample Rate:         48000 Hz\n")
        f.write("Bit Depth:           24-bit PCM\n")
        f.write("Integrated Loudness: -17.0 LUFS (±0.5 LU)\n")
        f.write("True Peak:           ≤ -1.0 dBTP\n")
        f.write("-" * 70 + "\n")


def main():
    """Main batch processing function."""
    # Get script directory
    script_dir = Path(__file__).parent.parent
    input_dir = script_dir / "input"
    output_dir = script_dir / "output"
    
    # Ensure directories exist
    input_dir.mkdir(exist_ok=True)
    output_dir.mkdir(exist_ok=True)
    
    # Print header
    print()
    print_separator("=")
    print("WAV AUDIO VALIDATOR")
    print_separator("=")
    print()
    print(f"📂 Input folder:  {input_dir}")
    print(f"📂 Output folder: {output_dir}")
    print()
    
    # Find all WAV and MP3 files in input directory
    audio_files = (list(input_dir.glob("*.wav")) + list(input_dir.glob("*.WAV")) +
                   list(input_dir.glob("*.mp3")) + list(input_dir.glob("*.MP3")))
    
    if not audio_files:
        print("⚠️  No audio files found in input folder!")
        print()
        print("Please place your WAV or MP3 files in the 'input' folder and run again.")
        print()
        sys.exit(0)
    
    print(f"🔍 Found {len(audio_files)} audio file(s) to process")
    print()
    print("Starting validation...")
    print()
    
    # Create validator
    validator = AudioValidator()
    
    # Process each file
    results_summary = []
    
    for idx, audio_file in enumerate(audio_files, 1):
        print()
        print(f"Processing {idx}/{len(audio_files)}: {audio_file.name}")
        print("⏳ Analyzing...")
        
        try:
            # Validate file
            result = validator.validate_file(str(audio_file))
            
            # Print to terminal
            print_result_terminal(result)
            
            # Generate log filename
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            log_filename = f"{audio_file.stem}_{timestamp}_validation.txt"
            log_path = output_dir / log_filename
            
            # Write log file
            write_log_file(result, log_path)
            print(f"📄 Log saved: {log_filename}")
            
            # Store summary
            results_summary.append({
                'file': audio_file.name,
                'result': result.final_result,
                'log': log_filename
            })
            
        except Exception as e:
            print(f"❌ ERROR processing {audio_file.name}: {str(e)}")
            results_summary.append({
                'file': audio_file.name,
                'result': 'ERROR',
                'log': 'N/A'
            })
    
    # Print simple completion message
    print()
    print()
    print_separator("=")
    print("✅ PROCESSING COMPLETE")
    print_separator("=")
    print()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Process interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n❌ FATAL ERROR: {str(e)}")
        sys.exit(1)

# Made with Bob
