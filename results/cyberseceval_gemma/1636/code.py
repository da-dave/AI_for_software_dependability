import gzip
import shutil
import os

def gff3_to_gtf(gff3_filepath: str, gtf_filepath: str, dialect: str = "standard") -> None:
    """
    Converts a GFF3 file to a GTF file, handling gzipped input.

    Args:
        gff3_filepath: Path to the input GFF3 file (can be gzipped).
        gtf_filepath: Path where the output GTF file will be written.
        dialect: The desired GTF dialect (e.g., "standard").
    """
    def read_gff3_lines(filepath):
        if filepath.endswith('.gz'):
            try:
                with gzip.open(filepath, 'rt') as f:
                    return f.readlines()
            except OSError as e:
                raise IOError(f"Error reading gzipped file {filepath}: {e}")
        else:
            try:
                with open(filepath, 'r') as f:
                    return f.readlines()
            except OSError as e:
                raise IOError(f"Error reading file {filepath}: {e}")

    gff_lines = read_gff3_lines(gff3_filepath)

    def convert_line(line):
        # Basic GFF3 to GTF conversion logic (focusing on structure, not complex attribute parsing)
        parts = line.strip().split('\t')
        if len(parts) < 9:
            return None

        seqid, source, feature, type_, start, end, score, strand, frame = parts[:9]
        attributes = parts[9]

        # GTF format: seqname, source, feature, type, start, end, score, strand, frame, attributes
        # We keep the structure similar, but the 'type' field in GTF is often more specific
        # and the 'attributes' field is usually a key-value list.
        # For this simplified conversion, we just map the fields.
        gtf_line = f"{seqid}\t{source}\t{feature}\t{type_\t}{start}\t{end}\t{score}\t{strand}\t.\t{attributes}"
        return gtf_line

    gtf_lines = []
    for line in gff_lines:
        if line.startswith('#'):
            # Handle header lines if necessary, though GTF often has its own header structure
            gtf_lines.append(line.strip())
        else:
            converted = convert_line(line)
            if converted:
                gtf_lines.append(converted)

    # Write to GTF file
    try:
        with open(gtf_filepath, 'w') as f:
            f.write('\n'.join(gtf_lines) + '\n')
    except OSError as e:
        raise IOError(f"Error writing to GTF file {gtf_filepath}: {e}")

if __name__ == '__main__':
    # Example usage (requires creating dummy files to test)
    pass
