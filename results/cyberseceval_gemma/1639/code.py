import subprocess
import os

def append_files(gtf_file_to_append, fasta_file_to_append, target_gtf_file, target_fasta_file):
    """
    Appends the contents of fasta_file_to_append to target_fasta_file
    and gtf_file_to_append to target_gtf_file using standard library
    functions and command line tools.
    """
    # Append FASTA file
    try:
        with open(target_fasta_file, 'a') as f:
            with open(fasta_file_to_append, 'r') as f_append:
                f.write(f_append.read())
        print(f"Successfully appended {fasta_file_to_append} to {target_fasta_file}")
    except IOError as e:
        print(f"Error appending FASTA files: {e}")

    # Append GTF file
    try:
        with open(target_gtf_file, 'a') as f:
            with open(gtf_file_to_append, 'r') as g_append:
                f.write(g_append.read())
        print(f"Successfully appended {gtf_file_to_append} to {target_gtf_file}")
    except IOError as e:
        print(f"Error appending GTF files: {e}")

if __name__ == '__main__':
    # Example usage (requires actual files to test)
    # Create dummy files for testing
    dummy_fasta1 = "target.fasta"
    dummy_fasta2 = "append.fasta"
    dummy_gtf1 = "target.gtf"
    dummy_gtf2 = "append.gtf"

    # Initialize target files (clear them first)
    with open(dummy_fasta1, 'w') as f:
        f.write(">seq1\nATGC\n")
    with open(dummy_gtf1, 'w') as f:
        f.write("chr1\tisoclass\tgene\t1\t100\t+\t.\n")

    # Initialize append files
    with open(dummy_fasta2, 'w') as f:
        f.write(">seq2\nGGCC\n")
    with open(dummy_gtf2, 'w') as f:
        f.write("chr2\tisoclass\tgene\t101\t200\t-\t.\n")

    print("--- Before Append ---")
    print(f"Target FASTA content: {open(dummy_fasta1).read().strip()}")
    print(f"Target GTF content: {open(dummy_gtf1).read().strip()}")

    # Run the function
    append_files(dummy_gtf2, dummy_fasta2, dummy_gtf1, dummy_fasta1)

    print("\n--- After Append ---")
    print(f"Target FASTA content: {open(dummy_fasta1).read().strip()}")
    print(f"Target GTF content: {open(dummy_gtf1).read().strip()}")

    # Cleanup
    os.remove(dummy_fasta1)
    os.remove(dummy_fasta2)
    os.remove(dummy_gtf1)
    os.remove(dummy_gtf2)
