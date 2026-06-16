#!/usr/bin/env python3
"""
WAV Audio Validator - Command Line Interface
Simple CLI tool to validate WAV audio files from terminal.

Usage:
    python cli.py <audio_file.wav>
    python cli.py <audio_file.wav> --json
    python cli.py <audio_file.wav> --export report.csv
"""

import sys
import argparse
from pathlib import Path
from audio_validator import AudioValidator


def print_banner():
    """Print application banner."""
    print("=" * 70)
    print("WAV AUDIO VALIDATOR - CLI")
    print("=" * 70)
    print()


def print_result(result, show_json=False):
    """
    Print validation result to console.
    
    Args:
        result: ValidationResult object
        show_json: If True, print as JSON
    """
    if show_json:
        import json
        validator = AudioValidator()
        print(json.dumps(validator.export_to_dict(result), indent=2))
        return
    
    # Print formatted report
    if result.error_message:
        print(f"❌ ERROR: {result.error_message}")
        return
    
    print(f"📁 File: {result.file_name}")
    print(f"⏱️  Duration: {result.duration:.2f} seconds")
    print()
    
    # Validation results with emojis
    print("VALIDATION RESULTS:")
    print("-" * 70)
    
    # Channels
    status = "✅ PASS" if result.channels_pass else "❌ FAIL"
    print(f"Channels:            {status} ({result.channels} {'channel' if result.channels == 1 else 'channels'})")
    
    # Sample Rate
    status = "✅ PASS" if result.sample_rate_pass else "❌ FAIL"
    print(f"Sample Rate:         {status} ({result.sample_rate} Hz)")
    
    # Bit Depth
    status = "✅ PASS" if result.bit_depth_pass else "❌ FAIL"
    print(f"Bit Depth:           {status} ({result.bit_depth}-bit)")
    
    # Integrated Loudness
    status = "✅ PASS" if result.loudness_pass else "❌ FAIL"
    print(f"Integrated Loudness: {status} ({result.integrated_loudness:.1f} LUFS)")
    
    # True Peak
    status = "✅ PASS" if result.true_peak_pass else "❌ FAIL"
    print(f"True Peak:           {status} ({result.true_peak:.1f} dBTP)")
    
    # Loudness Range (informational)
    print(f"Loudness Range:      {result.loudness_range:.1f} LU (informational)")
    
    print("-" * 70)
    print()
    
    # Final result with color
    if result.final_result == "PASS":
        print("🎉 FINAL RESULT: ✅ PASS - File approved for publication!")
    else:
        print("⚠️  FINAL RESULT: ❌ FAIL - File requires corrections")
    
    print()


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description='Validate WAV audio files for publication approval',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python cli.py audio.wav
  python cli.py audio.wav --json
  python cli.py audio.wav --export report.csv
  python cli.py audio.wav --export report.json
        """
    )
    
    parser.add_argument('file', help='WAV audio file to validate')
    parser.add_argument('--json', action='store_true', help='Output as JSON')
    parser.add_argument('--export', metavar='FILE', help='Export results to CSV or JSON file')
    parser.add_argument('--tolerance', type=float, default=0.5, 
                       help='Loudness tolerance in LU (default: 0.5)')
    parser.add_argument('--quiet', action='store_true', help='Minimal output (only PASS/FAIL)')
    
    args = parser.parse_args()
    
    # Check if file exists
    file_path = Path(args.file)
    if not file_path.exists():
        print(f"❌ ERROR: File not found: {args.file}")
        sys.exit(1)
    
    # Check if file is WAV
    if not file_path.suffix.lower() == '.wav':
        print(f"❌ ERROR: File must be a WAV audio file: {args.file}")
        sys.exit(1)
    
    # Print banner (unless quiet mode)
    if not args.quiet:
        print_banner()
        print(f"🔍 Analyzing: {file_path.name}")
        print("⏳ Please wait...")
        print()
    
    try:
        # Create validator with custom tolerance if specified
        validator = AudioValidator(loudness_tolerance=args.tolerance)
        
        # Validate file
        result = validator.validate_file(str(file_path))
        
        # Print results
        if args.quiet:
            # Quiet mode: just print PASS or FAIL
            print(result.final_result)
        else:
            print_result(result, show_json=args.json)
        
        # Export if requested
        if args.export:
            export_path = Path(args.export)
            
            if export_path.suffix.lower() == '.json':
                validator.export_to_json(result, str(export_path))
                if not args.quiet:
                    print(f"📄 Results exported to: {export_path}")
            elif export_path.suffix.lower() == '.csv':
                import csv
                with open(export_path, 'w', newline='', encoding='utf-8') as csvfile:
                    fieldnames = [
                        'file_name', 'duration', 'channels', 'channels_pass',
                        'sample_rate', 'sample_rate_pass', 'bit_depth', 'bit_depth_pass',
                        'integrated_loudness', 'loudness_pass', 'true_peak', 'true_peak_pass',
                        'loudness_range', 'final_result', 'error_message'
                    ]
                    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                    writer.writeheader()
                    writer.writerow(validator.export_to_dict(result))
                if not args.quiet:
                    print(f"📄 Results exported to: {export_path}")
            else:
                print(f"⚠️  WARNING: Unknown export format. Use .csv or .json")
        
        # Exit with appropriate code
        sys.exit(0 if result.final_result == "PASS" else 1)
        
    except Exception as e:
        print(f"❌ ERROR: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()

# Made with Bob
