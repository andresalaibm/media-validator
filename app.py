"""
Media Validator - Streamlit Web Application
Web interface for validating audio and video files against technical specifications.
"""

import streamlit as st
import sys
import os
import tempfile
import pandas as pd
from datetime import datetime
from pathlib import Path
import json

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from audio_validator import MediaValidator, ValidationResult

# Page configuration
st.set_page_config(
    page_title="Media Validator",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    .sub-header {
        text-align: center;
        color: #666;
        margin-bottom: 2rem;
    }
    .pass-badge {
        background-color: #10b981;
        color: white;
        padding: 0.25rem 0.75rem;
        border-radius: 0.25rem;
        font-weight: bold;
    }
    .fail-badge {
        background-color: #ef4444;
        color: white;
        padding: 0.25rem 0.75rem;
        border-radius: 0.25rem;
        font-weight: bold;
    }
    .warning-badge {
        background-color: #f59e0b;
        color: white;
        padding: 0.25rem 0.75rem;
        border-radius: 0.25rem;
        font-weight: bold;
    }
    .metric-card {
        background-color: #f9fafb;
        padding: 1rem;
        border-radius: 0.5rem;
        border: 1px solid #e5e7eb;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'validation_results' not in st.session_state:
    st.session_state.validation_results = []

if 'validator' not in st.session_state:
    try:
        st.session_state.validator = MediaValidator()
    except Exception as e:
        st.session_state.validator = None
        st.session_state.ffmpeg_error = str(e)


def format_result_badge(passed: bool, warning: bool = False) -> str:
    """Format a result as a colored badge."""
    if warning:
        return '<span class="warning-badge">⚠️ WARNING</span>'
    elif passed:
        return '<span class="pass-badge">✅ PASS</span>'
    else:
        return '<span class="fail-badge">❌ FAIL</span>'


def validate_file(uploaded_file) -> ValidationResult:
    """Validate an uploaded file."""
    # Save uploaded file to temporary location
    with tempfile.NamedTemporaryFile(delete=False, suffix=Path(uploaded_file.name).suffix) as tmp_file:
        tmp_file.write(uploaded_file.getvalue())
        tmp_path = tmp_file.name
    
    try:
        # Validate the file
        result = st.session_state.validator.validate_file(tmp_path)
        return result
    finally:
        # Clean up temporary file
        try:
            os.unlink(tmp_path)
        except:
            pass


def display_validation_result(result: ValidationResult):
    """Display validation result in a nice format."""
    st.markdown("---")
    
    # File info header
    col1, col2, col3 = st.columns([2, 1, 1])
    with col1:
        st.markdown(f"### 📄 {result.file_name}")
    with col2:
        st.markdown(f"**Type:** {result.file_type}")
    with col3:
        if result.is_video:
            st.markdown("🎥 **Video** (audio extracted)")
        else:
            st.markdown("🎵 **Audio**")
    
    # Duration
    st.markdown(f"**Duration:** {result.duration:.2f} seconds")
    
    # Validation criteria in columns
    st.markdown("#### Validation Results")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("**Channels**")
        st.markdown(f"{result.channels} channels", unsafe_allow_html=True)
        st.markdown(format_result_badge(result.channels_pass), unsafe_allow_html=True)
        
        st.markdown("**Sample Rate**")
        st.markdown(f"{result.sample_rate} Hz")
        st.markdown(format_result_badge(result.sample_rate_pass), unsafe_allow_html=True)
    
    with col2:
        st.markdown("**Bit Depth**")
        st.markdown(f"{result.bit_depth}-bit")
        st.markdown(format_result_badge(result.bit_depth_pass), unsafe_allow_html=True)
        
        st.markdown("**Loudness Range**")
        st.markdown(f"{result.loudness_range:.2f} LU")
    
    with col3:
        st.markdown("**Integrated Loudness**")
        st.markdown(f"{result.integrated_loudness:.2f} LUFS")
        st.markdown(format_result_badge(result.loudness_pass), unsafe_allow_html=True)
        
        st.markdown("**True Peak**")
        st.markdown(f"{result.true_peak:.2f} dBTP")
        st.markdown(format_result_badge(result.true_peak_pass, result.true_peak_warning), unsafe_allow_html=True)
    
    # Final result
    st.markdown("---")
    if result.final_result == "PASS":
        st.success(f"### ✅ FINAL RESULT: {result.final_result}")
    else:
        st.error(f"### ❌ FINAL RESULT: {result.final_result}")
    
    if result.error_message:
        st.warning(f"⚠️ {result.error_message}")


def main():
    """Main application."""
    
    # Header
    st.markdown('<div class="main-header">🎬 Media Validator</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">Validate audio (WAV, MP3) and video (MOV, MP4) files against technical specifications</div>', unsafe_allow_html=True)
    
    # Check FFmpeg availability
    if st.session_state.validator is None:
        st.error("### ⚠️ FFmpeg Not Found")
        st.error(st.session_state.get('ffmpeg_error', 'FFmpeg is required but not found.'))
        st.info("""
        **To use this application, FFmpeg must be installed:**
        
        - **macOS:** `brew install ffmpeg`
        - **Linux:** `sudo apt-get install ffmpeg`
        - **Windows:** Download from https://ffmpeg.org/download.html
        
        After installing FFmpeg, restart this application.
        """)
        return
    
    # Sidebar with validation criteria
    with st.sidebar:
        st.markdown("### 📋 Validation Criteria")
        
        st.markdown("**Required Specifications:**")
        st.markdown(f"- **Channels:** Stereo (2)")
        st.markdown(f"- **Sample Rate:** 48000 Hz")
        st.markdown(f"- **Bit Depth:** 24-bit PCM")
        st.markdown(f"- **Integrated Loudness:** -17.0 LUFS (±0.5 LU)")
        st.markdown(f"- **True Peak:** ≤ -1.0 dBTP")
        
        st.markdown("---")
        st.markdown("### 🎯 Supported Formats")
        st.markdown("**Audio:** WAV, MP3")
        st.markdown("**Video:** MOV, MP4")
        st.markdown("*(Audio is extracted from video files)*")
        
        st.markdown("---")
        st.markdown("### ℹ️ About")
        st.markdown("Compliant with **ITU-R BS.1770 / EBU R128** standards")
        st.markdown("IBM Internal Tool")
    
    # Main content area
    st.markdown("### 📤 Upload Media Files")
    
    # File uploader
    uploaded_files = st.file_uploader(
        "Choose audio or video files",
        type=['wav', 'mp3', 'mov', 'mp4'],
        accept_multiple_files=True,
        help="Upload one or more WAV, MP3, MOV, or MP4 files"
    )
    
    if uploaded_files:
        # Validate button
        if st.button("🔍 Validate Files", type="primary", use_container_width=True):
            # Clear previous results
            st.session_state.validation_results = []
            
            # Progress bar
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            # Validate each file
            for idx, uploaded_file in enumerate(uploaded_files):
                status_text.text(f"Validating {uploaded_file.name}...")
                
                try:
                    result = validate_file(uploaded_file)
                    st.session_state.validation_results.append(result)
                except Exception as e:
                    st.error(f"Error validating {uploaded_file.name}: {str(e)}")
                
                # Update progress
                progress_bar.progress((idx + 1) / len(uploaded_files))
            
            status_text.text("✅ Validation complete!")
            progress_bar.empty()
    
    # Display results
    if st.session_state.validation_results:
        st.markdown("---")
        st.markdown("## 📊 Validation Results")
        
        # Summary statistics
        total_files = len(st.session_state.validation_results)
        passed_files = sum(1 for r in st.session_state.validation_results if r.final_result == "PASS")
        failed_files = total_files - passed_files
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total Files", total_files)
        with col2:
            st.metric("Passed", passed_files, delta=None if passed_files == 0 else "✅")
        with col3:
            st.metric("Failed", failed_files, delta=None if failed_files == 0 else "❌")
        
        # Display each result
        for result in st.session_state.validation_results:
            display_validation_result(result)
        
        # Export options
        st.markdown("---")
        st.markdown("### 💾 Export Results")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Export to CSV
            if st.button("📄 Export to CSV", use_container_width=True):
                # Convert results to DataFrame
                data = []
                for result in st.session_state.validation_results:
                    data.append({
                        'File Name': result.file_name,
                        'Type': result.file_type,
                        'Duration (s)': result.duration,
                        'Channels': result.channels,
                        'Channels Pass': result.channels_pass,
                        'Sample Rate': result.sample_rate,
                        'Sample Rate Pass': result.sample_rate_pass,
                        'Bit Depth': result.bit_depth,
                        'Bit Depth Pass': result.bit_depth_pass,
                        'Integrated Loudness (LUFS)': result.integrated_loudness,
                        'Loudness Pass': result.loudness_pass,
                        'True Peak (dBTP)': result.true_peak,
                        'True Peak Pass': result.true_peak_pass,
                        'Loudness Range (LU)': result.loudness_range,
                        'Final Result': result.final_result
                    })
                
                df = pd.DataFrame(data)
                csv = df.to_csv(index=False)
                
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                st.download_button(
                    label="⬇️ Download CSV",
                    data=csv,
                    file_name=f"validation_results_{timestamp}.csv",
                    mime="text/csv",
                    use_container_width=True
                )
        
        with col2:
            # Export to JSON
            if st.button("📋 Export to JSON", use_container_width=True):
                # Convert results to JSON
                data = [vars(result) for result in st.session_state.validation_results]
                json_str = json.dumps(data, indent=2)
                
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                st.download_button(
                    label="⬇️ Download JSON",
                    data=json_str,
                    file_name=f"validation_results_{timestamp}.json",
                    mime="application/json",
                    use_container_width=True
                )


if __name__ == "__main__":
    main()

# Made with Bob
