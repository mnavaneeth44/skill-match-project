"""Temporary runner helper.

This file is executed by some editors when you click "Run file". The previous
content simply referenced a bare name which caused a NameError. Replace it
with a small helper that runs the project's import checks (`check_env.py`) and
falls back to the run helper (`run_project.py`).
"""

def _main():
	# Prefer a non-blocking import-check first
	try:
		from check_env import main as check_main
		check_main()
		return
	except Exception:
		pass

	# If check_env isn't available, try the run helper (this may start the app)
	try:
		from run_project import main as run_main
		run_main()
	except Exception as e:
		print("Unable to run project helpers:", e)


if __name__ == '__main__':
	_main()