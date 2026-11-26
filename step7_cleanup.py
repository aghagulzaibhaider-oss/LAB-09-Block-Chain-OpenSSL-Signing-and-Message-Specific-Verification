# Step 7: Delete the temporary keys and files (keys were for the lab only)
import shutil
shutil.rmtree('lab09_work', ignore_errors=True)
print('Temporary keys deleted. NEVER share a real private key.')
print('Step 7 OK')
