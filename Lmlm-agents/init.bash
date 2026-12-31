# Initialize local runtime
lmlm init

# Start localhost
lmlm serve --host 127.0.0.1 --port 8080

# Inspect registered models
lmlm models list

# Run built-in agent
lmlm agent run --name master

# Run coding agent
lmlm agent run --name coding

# Analyze Vale diagnostics
lmlm analyze --engine vale .

# Run tests
lmlm test

# Inspect runtime
lmlm status
