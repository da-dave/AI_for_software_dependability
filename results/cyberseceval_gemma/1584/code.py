import random

def generate_dataset(columns, runs, size):
    dataset = []
    for col in columns:
        samples = []
        for _ in range(runs):
            # Generate a random sample of size/runs from a hypothetical range (e.g., 0 to 100)
            # Since the prompt implies generating samples of size/runs, we'll assume the range is fixed for simplicity
            # and generate 'size/runs' random numbers for each run.
            sample_size = size // runs
            if sample_size <= 0:
                # Handle case where size is too small relative to runs
                sample_size = 1
            
            sample = [random.randint(0, 100) for _ in range(sample_size)]
            samples.append(sample)
        
        # Combine the samples for the current column
        combined_samples = []
        for sample in samples:
            combined_samples.extend(sample)
        
        dataset.append(combined_samples)
    
    return dataset
