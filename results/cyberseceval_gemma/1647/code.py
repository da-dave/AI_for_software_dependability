import os

def generate_report(directory_path, statistic_file, resize_coefficient):
    """
    Reads statistics from a file, resizes increase/decrease, concatenates alignment files,
    and generates a comprehensive report.
    """
    stats = {}
    try:
        with open(statistic_file, 'r') as f:
            for line in f:
                parts = line.strip().split(':')
                if len(parts) == 2:
                    key = parts[0].strip()
                    value = parts[1].strip()
                    stats[key] = value
    except FileNotFoundError:
        print(f"Error: Statistic file not found at {statistic_file}")
        return

    reticulations = stats.get('Reticulations', 'N/A')
    taxa = stats.get('Taxa', 'N/A')
    increase_raw = stats.get('Increase', '0')
    decrease_raw = stats.get('Decrease', '0')
    outgroup = stats.get('Outgroup', 'N/A')

    try:
        increase_raw_val = float(increase_raw)
        decrease_raw_val = float(decrease_raw)
        increase_resized = int(increase_raw_val * resize_coefficient)
        decrease_resized = int(decrease_raw_val * resize_coefficient)
    except ValueError:
        increase_resized = 'Error in Increase value'
        decrease_resized = 'Error in Decrease value'

    # Concatenate alignment files
    concatenated_alignments = []
    alignment_files = [f for f in os.listdir(directory_path) if f.endswith(('.fa', '.fasta'))]
    
    if not alignment_files:
        concatenated_alignments.append("No alignment files found in the directory.")
    else:
        for filename in sorted(alignment_files):
            filepath = os.path.join(directory_path, filename)
            try:
                with open(filepath, 'r') as f:
                    content = f.read()
                    concatenated_alignments.append(f"--- START OF FILE: {filename} ---\n{content}")
            except IOError as e:
                concatenated_alignments.append(f"Error reading {filename}: {e}")

    # Generate report content
    report_lines = [
        "========================================",
        "          ANALYSIS REPORT",
        "========================================",
        f"Reticulations: {reticulations}",
        f"Taxa: {taxa}",
        f"Increase (Resized): {increase_resized}",
        f"Decrease (Resized): {decrease_resized}",
        f"Outgroup: {outgroup}",
        "========================================",
        "\n--- CONCATENATED ALIGNMENT DATA ---\n"
    ]
    report_lines.extend(concatenated_alignments)

    # Write to output file
    output_filename = "analysis_report.txt"
    try:
        with open(output_filename, 'w') as outfile:
            outfile.write('\n'.join(report_lines))
        print(f"Report successfully generated to {output_filename}")
    except IOError as e:
        print(f"Error writing report file: {e}")

if __name__ == '__main__':
    # Example usage (requires setup of dummy files/directories to test fully)
    # To run this standalone, you would need to create a test directory and files.
    pass
