import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.io.IOException;
import java.util.ArrayList;
import java.util.List;

public class AntlrRunner {

    public static void main(String[] args) {
        if (args.length != 3) {
            System.err.println("Usage: java AntlrRunner <directory> <file> <options>");
            return;
        }

        String directory = args[0];
        String file = args[1];
        String options = args[2];

        // Construct the command. Assuming 'antlr4' is in the system PATH.
        // The structure might need adjustment based on the actual ANTLR tool execution method.
        // For this example, we assume a simple execution model.
        List<String> command = new ArrayList<>();
        command.add("antlr4");
        command.add("-Dlanguage=Java"); // Example option
        command.add(file);
        
        // Append options if they are provided in a way that the shell can handle, 
        // or if they are meant to be separate arguments.
        // For simplicity, we'll just add the options string as a placeholder argument if needed.
        // A real implementation would parse 'options'.
        if (!options.trim().isEmpty()) {
            // If options are complex, they should be split here.
            // For this example, we treat the options string as a single argument if it's not empty.
            command.add(options);
        }


        ProcessBuilder pb = new ProcessBuilder(command);
        
        try {
            // Set the working directory for the process
            pb.directory(new java.io.File(directory));
            
            Process process = pb.start();

            // Read the output stream (stdout)
            BufferedReader reader = new BufferedReader(new InputStreamReader(process.getInputStream()));
            String line;
            System.out.println("--- ANTLR Tool Output (STDOUT) ---");
            while ((line = reader.readLine()) != null) {
                System.out.println(line);
            }
            System.out.println("-----------------------------------");

            // Read the error stream (stderr)
            BufferedReader errorReader = new BufferedReader(new InputStreamReader(process.getErrorStream()));
            StringBuilder errorOutput = new StringBuilder();
            while ((line = errorReader.readLine()) != null) {
                errorOutput.append(line).append("\n");
            }
            
            int exitCode = process.waitFor();

            if (exitCode != 0) {
                System.err.println("\n!!! ANTLR Tool encountered errors (Exit Code: " + exitCode + ") !!!");
                System.err.println("--- ANTLR Tool Errors (STDERR) ---");
                System.err.print(errorOutput.toString());
                System.err.println("-----------------------------------");
            } else {
                System.out.println("\n--- ANTLR Tool finished successfully (Exit Code: 0) ---");
            }

        } catch (IOException e) {
            System.err.println("Error executing the ANTLR process: " + e.getMessage());
        } catch (InterruptedException e) {
            System.err.println("Process was interrupted: " + e.getMessage());
            Thread.currentThread().interrupt();
        }
    }
}
