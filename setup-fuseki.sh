#!/bin/bash
# Setup Fuseki triple store for MRVO

echo "Setting up Fuseki for MRVO..."

# Create directories
mkdir -p fuseki_base/databases
mkdir -p fuseki_base/backups

# Download Fuseki if not present
if [ ! -f "fuseki-server.jar" ]; then
    echo "Downloading Fuseki..."
    wget https://repo1.maven.org/maven2/org/apache/jena/jena-fuseki-server/4.7.0/jena-fuseki-server-4.7.0.jar
    mv jena-fuseki-server-4.7.0.jar fuseki-server.jar
fi

echo "Fuseki setup complete. Run with: java -jar fuseki-server.jar"