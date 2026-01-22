# s4sg2026

## Setup for Collaborators

To ensure notebook outputs are excluded from Git commits, please run these commands after cloning:

```bash
pip install nbstripout
nbstripout --install
git config --local filter.nbstripout.clean "python -m nbstripout --keep-id"
```

This will automatically strip notebook cell outputs before each commit while keeping them on your local machine and preserving cell IDs.