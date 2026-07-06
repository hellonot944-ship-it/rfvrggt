"""
Run this once during build to install a .pth file into the venv.
A .pth file is automatically loaded by Python on startup - more reliable than PYTHONPATH.
"""
import site
import os

# Find the venv site-packages
venv_path = '/app/.venv'
for py_ver in ['python3.13', 'python3.12', 'python3.11']:
    site_pkgs = f'{venv_path}/lib/{py_ver}/site-packages'
    if os.path.exists(site_pkgs):
        pth_file = f'{site_pkgs}/lamlibaas.pth'
        with open(pth_file, 'w') as f:
            f.write('/app\n')
        print(f'Created {pth_file}')
        break
else:
    print('Could not find site-packages, using sys.path fallback')
