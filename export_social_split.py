"""Export the exact final fMRI recording order, split indices and checksums."""
from pathlib import Path
import numpy as np, json, hashlib
root=Path.cwd()
src=root/'boundary_fixed_dataset_results'/'combined_signals.npz'
with np.load(src,allow_pickle=False) as f:
    keys=['targets','groups','subject_ids','scan_labels','train_indices','val_indices','test_indices','label_names','tr']
    manifest={k:f[k].tolist() for k in keys}
    for key in ['signals','roi_coordinates']:
        manifest[key+'_sha256']=hashlib.sha256(np.ascontiguousarray(f[key]).tobytes()).hexdigest()
(root/'social_split_manifest.json').write_text(json.dumps(manifest,indent=2))
print('Saved social_split_manifest.json; no ROI time series exported.')
