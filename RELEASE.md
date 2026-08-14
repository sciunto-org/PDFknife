How to release
==============

* Update CHANGELOG
* Bump version with bumpver:
    uv run bumpver update --patch
* Send the package on pypi
    rm -rf dist/ && uv build
    uv tool run twine upload dist/*
