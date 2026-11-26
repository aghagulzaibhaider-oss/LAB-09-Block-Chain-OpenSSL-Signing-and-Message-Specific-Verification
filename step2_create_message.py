# Step 2: Create the working folder and the fictitious message to sign
# Optional: python3 step2_create_message.py --message "College-A issued MOCK-2026-005"
import argparse, pathlib
p = argparse.ArgumentParser()
p.add_argument('--message', default='University issued certificate C-777')
a, _ = p.parse_known_args()

d = pathlib.Path('lab09_work'); d.mkdir(exist_ok=True)
(d / 'message.txt').write_text(a.message + '\n', encoding='utf-8')
print('Message saved:', a.message)
print('Step 2 OK')
