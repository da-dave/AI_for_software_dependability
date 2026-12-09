import subprocess
import sys

def read_bam_contents(bam_file_path):
    """
    Reads the contents of a BAM file by executing a command-line tool (samtools view)
    and returns a list of the lines, discarding the header.
    """
    try:
        # We use 'samtools view' to view the contents.
        # By piping the output, we can read it line by line.
        # We assume the BAM file is readable by samtools.
        command = ['samtools', 'view', '-h', bam_file_path]
        
        # Note: samtools view -h usually prints the header, but we are reading the output
        # and will manually discard the header lines (which typically start with '@').
        # A more robust way to get only records is often to use samtools view without -h
        # and then filter, but to fulfill the requirement of using a subprocess to view contents,
        # we read all lines and filter.
        
        process = subprocess.run(
            ['samtools', 'view', bam_file_path],
            capture_output=True,
            text=True,
            check=True
        )
        
        all_lines = process.stdout.splitlines()
        
        # Discard the header lines (which start with '@')
        data_lines = [line for line in all_lines if not line.startswith('@')]
        
        return data_lines
    except FileNotFoundError:
        print("Error: 'samtools' command not found. Please ensure samtools is installed and in your PATH.", file=sys.stderr)
        return []
    except subprocess.CalledProcessError as e:
        print(f"Error executing samtools: {e.stderr}", file=sys.stderr)
        return []
    except Exception as e:
        print(f"An unexpected error occurred: {e}", file=sys.stderr)
        return []
