# 1. Install Python 3.11 (skip if already installed)
brew install python@3.11

# 2. Set up the project folder
mkdir -p ~/Projects/gen-ai-course
cd ~/Projects/gen-ai-course

# 3. Unzip the course here
unzip ~/Downloads/gen_ai_course.zip

# 4. Create the testai venv with Python 3.11 specifically
$(brew --prefix python@3.11)/bin/python3.11 -m venv testai

# 5. Activate it
source testai/bin/activate

# 6. Confirm you're on 3.11
python --version           # should say Python 3.11.x

# 7. Install dependencies (takes ~2 min on first run)
cd gen_ai_course
pip install --upgrade pip
pip install -r requirements.txt

# 8. Register this venv as a Jupyter kernel
python -m ipykernel install --user --name testai --display-name "Python 3.11 (testai)"

# 9. Launch
jupyter lab