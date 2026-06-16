# Usage Examples - WAV Audio Validator

This document provides practical examples of using the WAV Audio Validator application.

## Table of Contents
1. [Basic Usage](#basic-usage)
2. [Batch Processing](#batch-processing)
3. [Understanding Results](#understanding-results)
4. [Exporting Reports](#exporting-reports)
5. [Common Scenarios](#common-scenarios)
6. [Troubleshooting Examples](#troubleshooting-examples)

---

## Basic Usage

### Example 1: Validating a Single File

**Scenario:** You have a podcast episode that needs validation before publication.

**Steps:**
1. Launch WAV Audio Validator
2. Drag `podcast_episode_01.wav` into the drop zone
3. Wait for analysis to complete
4. Review the results

**Expected Output:**
```
File: podcast_episode_01.wav
Duration: 3600.00 seconds

Channels: PASS (2 channels)
Sample Rate: PASS (48000 Hz)
Bit Depth: PASS (24-bit)
Integrated Loudness: PASS (-17.1 LUFS)
True Peak: PASS (-1.2 dBTP)
Loudness Range: 8.3 LU

FINAL RESULT: PASS
```

**Interpretation:** ✅ File is ready for publication

---

### Example 2: File with Incorrect Sample Rate

**Scenario:** Audio was exported at 44.1 kHz instead of 48 kHz.

**Result:**
```
File: audio_44khz.wav
Duration: 180.00 seconds

Channels: PASS (2 channels)
Sample Rate: FAIL (44100 Hz)
Bit Depth: PASS (24-bit)
Integrated Loudness: PASS (-17.0 LUFS)
True Peak: PASS (-1.5 dBTP)
Loudness Range: 6.2 LU

FINAL RESULT: FAIL
```

**Action Required:** ❌ Re-export audio at 48000 Hz sample rate

---

### Example 3: Loudness Too High

**Scenario:** Audio is too loud and exceeds the target range.

**Result:**
```
File: too_loud.wav
Duration: 240.00 seconds

Channels: PASS (2 channels)
Sample Rate: PASS (48000 Hz)
Bit Depth: PASS (24-bit)
Integrated Loudness: FAIL (-15.2 LUFS)
True Peak: FAIL (-0.3 dBTP)
Loudness Range: 4.1 LU

FINAL RESULT: FAIL
```

**Action Required:** ❌ Reduce gain/volume and re-export
- Target: -17.0 LUFS (±0.5 LU)
- Current: -15.2 LUFS (too loud by 1.8 LU)
- True Peak also exceeds -1.0 dBTP threshold

---

## Batch Processing

### Example 4: Validating Multiple Episodes

**Scenario:** You have 10 podcast episodes to validate.

**Steps:**
1. Select all 10 WAV files in File Explorer
2. Drag them all into the validator
3. Wait for batch processing to complete
4. Review all results in the results panel

**Sample Output:**
```
File: episode_01.wav
...
FINAL RESULT: PASS

======================================================================

File: episode_02.wav
...
FINAL RESULT: PASS

======================================================================

File: episode_03.wav
...
FINAL RESULT: FAIL

======================================================================

[... continues for all files ...]
```

**Next Steps:**
- Export results to CSV for record keeping
- Re-process any files that failed
- Validate corrected files again

---

## Understanding Results

### Example 5: Interpreting Loudness Range (LRA)

**Result:**
```
Loudness Range: 12.5 LU
```

**Interpretation:**
- **Low LRA (< 5 LU):** Heavily compressed/limited audio
- **Medium LRA (5-10 LU):** Typical for broadcast/podcast
- **High LRA (> 10 LU):** Dynamic content (music, drama)

**Note:** LRA is informational only and doesn't affect PASS/FAIL status.

---

### Example 6: Understanding True Peak

**What is True Peak?**
True Peak measures the actual peak level that occurs between samples, preventing clipping during digital-to-analog conversion.

**Example Results:**

**Good:**
```
True Peak: PASS (-1.2 dBTP)
```
✅ Safe headroom, no risk of clipping

**Borderline:**
```
True Peak: PASS (-1.0 dBTP)
```
✅ Passes but at the limit

**Failed:**
```
True Peak: FAIL (-0.5 dBTP)
```
❌ Risk of clipping, reduce levels

---

## Exporting Reports

### Example 7: Exporting to CSV

**Use Case:** You need to maintain a validation log for all published content.

**Steps:**
1. Validate all files
2. Click "Export CSV"
3. Save as `validation_log_2026_06.csv`
4. Open in Excel

**CSV Content:**
```csv
file_name,duration,channels,channels_pass,sample_rate,sample_rate_pass,bit_depth,bit_depth_pass,integrated_loudness,loudness_pass,true_peak,true_peak_pass,loudness_range,final_result,error_message
episode_01.wav,3600.0,2,True,48000,True,24,True,-17.1,True,-1.2,True,8.3,PASS,
episode_02.wav,3600.0,2,True,48000,True,24,True,-16.8,True,-1.5,True,7.9,PASS,
episode_03.wav,3600.0,2,True,44100,False,24,True,-17.0,True,-1.3,True,8.1,FAIL,
```

**Benefits:**
- Track validation history
- Identify patterns in failures
- Generate reports for stakeholders

---

### Example 8: Exporting to JSON

**Use Case:** Integrate validation results with automated workflows.

**Steps:**
1. Validate files
2. Click "Export JSON"
3. Save as `validation_results.json`

**JSON Content:**
```json
[
  {
    "file_name": "episode_01.wav",
    "duration": 3600.0,
    "channels": 2,
    "channels_pass": true,
    "sample_rate": 48000,
    "sample_rate_pass": true,
    "bit_depth": 24,
    "bit_depth_pass": true,
    "integrated_loudness": -17.1,
    "loudness_pass": true,
    "true_peak": -1.2,
    "true_peak_pass": true,
    "loudness_range": 8.3,
    "final_result": "PASS",
    "error_message": null
  }
]
```

**Use Cases:**
- Automated publishing pipelines
- Integration with DAM systems
- Custom reporting tools

---

## Common Scenarios

### Example 9: Mono File Instead of Stereo

**Problem:**
```
Channels: FAIL (1 channel)
```

**Solution:**
1. Open audio in your DAW
2. Convert mono track to stereo:
   - Duplicate mono track to both L/R channels
   - Or use stereo widening if appropriate
3. Export as stereo WAV
4. Re-validate

---

### Example 10: 16-bit Instead of 24-bit

**Problem:**
```
Bit Depth: FAIL (16-bit)
```

**Solution:**
1. Open audio in your DAW
2. Check export settings
3. Set bit depth to 24-bit
4. Re-export
5. Re-validate

**Important:** Simply converting 16-bit to 24-bit doesn't add quality. Always work in 24-bit from the start.

---

### Example 11: Loudness Too Quiet

**Problem:**
```
Integrated Loudness: FAIL (-18.2 LUFS)
```

**Solution:**
1. Open audio in your DAW
2. Apply gain/normalization:
   - Increase by approximately 1.2 dB
   - Or use loudness normalization plugin targeting -17 LUFS
3. Ensure True Peak stays below -1.0 dBTP
4. Re-export
5. Re-validate

---

## Troubleshooting Examples

### Example 12: File Won't Validate

**Error Message:**
```
ERROR: File not found: C:\path\to\file.wav
```

**Solutions:**
- Check file path is correct
- Ensure file hasn't been moved or deleted
- Check file permissions

---

### Example 13: FFmpeg Error

**Error Message:**
```
ERROR: FFmpeg not found. Please install FFmpeg and add it to PATH.
```

**Solution:**
1. Install FFmpeg (see INSTALL.md)
2. Add to system PATH
3. Restart the application
4. Verify: Open Command Prompt and type `ffmpeg -version`

---

### Example 14: Corrupted File

**Error Message:**
```
ERROR: Could not parse loudness data from FFmpeg output
```

**Possible Causes:**
- File is corrupted
- File is not a valid WAV
- File has unusual encoding

**Solutions:**
1. Try opening file in audio editor
2. Re-export from source
3. Check file integrity
4. Ensure file is PCM WAV, not compressed

---

## Advanced Usage

### Example 15: Adjusting Tolerance

**Scenario:** Your organization uses -16 LUFS instead of -17 LUFS.

**Steps:**
1. Open `config.json`
2. Modify:
```json
{
  "validation_criteria": {
    "target_loudness": -16.0,
    "loudness_tolerance": 0.5
  }
}
```
3. Save and restart application
4. New validation range: -15.5 to -16.5 LUFS

---

### Example 16: Batch Validation Workflow

**Professional Workflow:**

1. **Prepare Files:**
   - Place all files in a dedicated folder
   - Use consistent naming convention

2. **Validate:**
   - Drag entire folder into validator
   - Wait for batch processing

3. **Review:**
   - Scroll through all results
   - Note any failures

4. **Export:**
   - Export to CSV for records
   - Save with date: `validation_2026_06_11.csv`

5. **Fix Failures:**
   - Create list of failed files
   - Process corrections
   - Re-validate

6. **Archive:**
   - Keep validation reports
   - Store with published content

---

## Tips and Best Practices

### Tip 1: Pre-Validation Checklist
Before validating, ensure:
- [ ] Files are exported as WAV
- [ ] Sample rate is 48000 Hz
- [ ] Bit depth is 24-bit
- [ ] Files are stereo
- [ ] Loudness normalization applied in DAW

### Tip 2: Efficient Batch Processing
- Validate in batches of 10-20 files
- Larger batches take longer
- Monitor progress bar

### Tip 3: Keeping Records
- Export validation results after each session
- Use consistent file naming
- Store reports with published content

### Tip 4: Quality Control
- Always validate final exports
- Don't skip validation for "quick" releases
- Re-validate after any changes

---

## Summary

The WAV Audio Validator helps ensure your audio meets technical specifications before publication. Key points:

- ✅ **PASS** = Ready for publication
- ❌ **FAIL** = Requires correction
- 📊 Export results for record keeping
- 🔄 Re-validate after corrections
- ⚙️ Customize settings via config.json

For more information, see README.md and INSTALL.md.