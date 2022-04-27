#Installation or requirements
- Install the requirements before running
- `pip install -r requirements.txt`

## Run script
`python -m codingtest`

##Tests
To test run:
`python -m pytest prime_finder_tests.py`

###Reqirements
Add any new dependencies to requirements.in
To build the requirements.txt run:

`pip-compile requirements.in`

###Commit hooks

1. Install pre-commit following the install instructions above
Verify the install:
`pre-commit --version`

2. Install the git hook scripts

`pre-commit install`

now pre-commit will run automatically on git commit!

3. (optional) Run against all the files
it's usually a good idea to run the hooks against all of the files when adding new hooks (usually pre-commit will only run on the changed files during git hooks)

`$ pre-commit run --all-files`


###Build

`python -m build`

###Notes

- I have used type annotations to ensure the input is an int.
- I have added error handling.
