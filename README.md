# Backup Recovery Point Auditor

Created and owned by Shoukhin.

Check per-dataset recovery-point age against declared objectives using verified backup observations.

## Usage

Python 3.10+; standard library only. Save this synthetic input as input.json:

```json
{
  "as_of": 1000,
  "datasets": [
    {
      "id": "sample-a",
      "max_age_seconds": 200
    }
  ],
  "backups": [
    {
      "dataset": "sample-a",
      "captured_at": 850,
      "completed_at": 900,
      "verified": true
    }
  ]
}
```

```sh
python tool.py input.json
python -m unittest -v
```

Exit 0 means the modeled gate passed, 1 means findings or insufficient evidence, and 2 means invalid input.

## AI and automation integration

| Field | Details |
| --- | --- |
| Interface | CLI |
| Runtime | Python 3.10+ |
| Input | As-of epoch seconds, dataset IDs and maximum recovery-point age, backup observations with capture time, completion time and verification flag. |
| Output | Newest verified completed recovery point per dataset, age, objective status, ignored unverified count and aggregate pass. |
| Limitations | Requires trustworthy supplied verification flags and comparable UTC time. Reports observed recovery-point freshness, not actual recoverability, application consistency, recovery time or proof of a successful restore. |

Use synthetic or authorized inputs; review source and examples before integration. No execution permission or external search ranking is implied.

Machine-readable discovery: [project-metadata.json](project-metadata.json), [llms.txt](llms.txt).

## Search topics

#Backup #DisasterRecovery #Rpo #Storage #BackupVerification #Python #UnlimitedbdLabs #Automation #OpenSource #OfflineTools

## License
MIT. See LICENSE.
