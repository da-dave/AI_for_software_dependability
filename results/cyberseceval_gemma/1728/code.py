def create_dma_system(num_dma_controllers, num_cpu_sequencers, num_directory_controllers):
    cpu_sequencers = []
    directory_controllers = []
    dma_controllers = []

    # Create CPU sequencers
    for i in range(num_cpu_sequencers):
        cpu_sequencers.append(f"CPU_Seq_{i}")

    # Create Directory controllers
    for i in range(num_directory_controllers):
        directory_controllers.append(f"Dir_Ctrl_{i}")

    # Create DMA controllers and associate them with sequencers
    for i in range(num_dma_controllers):
        dma_controller = {
            "id": f"DMA_Ctrl_{i}",
            "configuration": f"Config_Level_{i}",
            "associated_cpu_sequencers": [f"CPU_Seq_{j}" for j in range(min(num_cpu_sequencers, 2))] # Example association
        }
        dma_controllers.append(dma_controller)

    return (cpu_sequencers, directory_controllers, dma_controllers)
