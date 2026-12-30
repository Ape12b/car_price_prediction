# Car price prediction — initial regression scaffold

Initial structure for a TensorFlow regression experiment. The existing repository currently contains the scaffold generator, dependency list and placeholder configuration/pipeline/notebook/template files. **There is no trained price model, dataset, DVC stage or prediction service here yet.**

| Path | Current role |
| --- | --- |
| `template.py` | Generates the initial project layout |
| `src/cnnRegression/` | Placeholder package structure |
| `config/config.yaml`, `params.yaml`, `dvc.yaml` | Configuration/stage placeholders |
| `research/trials.ipynb` | Placeholder, not an executed notebook |
| `templates/index.html` | Placeholder, not an application page |

The historical dependency list pins TensorFlow 2.12 and MLflow 2.2.2. Do not mistake successful installation for a working estimator.

A defensible next experiment would begin with a sourced, licensed dataset, clearly define currency, mileage and vehicle year, compare a simple baseline to a model using a held-out split, and report errors rather than success claims without evidence.

## Scaffold generator (review branch)
To generate a fresh layout in a different empty or disposable directory:

```bash
python template.py --root ../regression-sandbox
python -m unittest test_template.py
```

The generator creates an empty valid notebook document and basic text placeholders using exclusive file creation. Re-running it leaves already-existing files untouched; in particular, it intentionally does not overwrite the old placeholders, dependency list or experiments. Tests use temporary directories and exercise preservation and idempotence, not ML training.
