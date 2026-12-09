def evaluate_commands(commands, minimizer, parameters, chi2, ndf, normalizedChi2):
    for command in commands:
        command_name = command[0]
        args = command[1:]
        try:
            getattr(minimizer, command_name)(*args)
        except Exception as e:
            parameters[:] = minimizer.parameters
            chi2[:] = minimizer.chi2
            ndf[:] = minimizer.ndf
            normalizedChi2[:] = minimizer.normalizedChi2
            raise e
