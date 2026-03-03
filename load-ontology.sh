#!/bin/bash
# Load ontology into Fuseki

FUSEKI_URL="http://localhost:3030/mrvo"
ONTOLOGY_FILE=$1

if [ -z "$ONTOLOGY_FILE" ]; then
    echo "Usage: ./load-ontology.sh <ontology-file>"
    exit 1
fi

echo "Loading $ONTOLOGY_FILE into Fuseki..."

curl -X PUT -H "Content-Type: text/turtle"      --data-binary "@$ONTOLOGY_FILE"      "$FUSEKI_URL/data"

echo "Done."