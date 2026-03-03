# Installation Guide

## Prerequisites
- Python 3.8+
- Java 11+ (for Fuseki)
- Docker (optional)

## Installation Steps

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/mrvo-framework.git
   cd mrvo-framework
   ```

2. Create virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   pip install -e .
   ```

4. Start Fuseki (optional):
   ```bash
   ./scripts/setup-fuseki.sh
   java -jar fuseki-server.jar
   ```

5. Load sample data:
   ```bash
   mrvo load data/sample/mrl-nextgen-full.ttl
   ```