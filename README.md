# s4sg2026

## Setup for Collaborators

To ensure notebook outputs are excluded from Git commits (keeping the repository clean), please run these commands after cloning:

```bash
pip install nbstripout
nbstripout --install --attributes .gitattributes
```

This will automatically strip notebook cell outputs before each commit while keeping them on your local machine. The `.gitattributes` file configures which files this applies to.