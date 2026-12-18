# Step 7: Password + Account Security — Ela Create Cheyyali, Ela Use Cheyyali

> **Safety rule / Mukhyamaina rule:** Practice only on your own devices,
> your own network, lab apps, or CTFs. Permission lekunda vere valla
> system/camera/account meeda try cheyyadam crime. Ethical hacker ante
> permission tho test chesi, problem fix cheyyadaniki help chese vadu.

## Tool ela create chesam? / How was the tool created?

Hash identifier hash length + format batti MD5/SHA-256/bcrypt ani guess chesthundi. Idi crack cheyyadu, type matrame chepthundi.

Kotta tool create cheyyali ante ade pattern:
1. `tools/` folder lo kotta Python file create cheyyi
2. `argparse` tho command-line options pettu (`--help` automatic ga vasthundi)
3. Python standard library matrame use cheyyi (install problems undavu)
4. `tests/test_tools.py` lo test add cheyyi
5. `docs/USAGE.md` lo usage rayi

## Tool ela use cheyyali? / How to use it (lab lo matrame)

1. `python tools/password_strength.py`
2. `python tools/hash_identifier.py 5d41402abc4b2a76b9719d911017c592`
3. Important accounts (Gmail, GitHub, bank) ki MFA on cheyyi

## Result artham / Understanding the output

Output choosi problem unda leda decide cheyyi, tarvata fix cheyyi —
ade ethical hacking pani: **find -> report -> fix**.

## Tools list

Ee step tools anni: [01-tools.md](01-tools.md)
