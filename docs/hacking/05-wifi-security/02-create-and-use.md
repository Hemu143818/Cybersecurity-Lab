# Step 5: Wi-Fi Security (Own Router) — Ela Create Cheyyali, Ela Use Cheyyali

> **Safety rule / Mukhyamaina rule:** Practice only on your own devices,
> your own network, lab apps, or CTFs. Permission lekunda vere valla
> system/camera/account meeda try cheyyadam crime. Ethical hacker ante
> permission tho test chesi, problem fix cheyyadaniki help chese vadu.

## Tool ela create chesam? / How was the tool created?

Password checker entropy calculate chesthundi: length + character types batti weak/strong ani chepthundi.

Kotta tool create cheyyali ante ade pattern:
1. `tools/` folder lo kotta Python file create cheyyi
2. `argparse` tho command-line options pettu (`--help` automatic ga vasthundi)
3. Python standard library matrame use cheyyi (install problems undavu)
4. `tests/test_tools.py` lo test add cheyyi
5. `docs/USAGE.md` lo usage rayi

## Tool ela use cheyyali? / How to use it (lab lo matrame)

1. `python tools/password_strength.py`
2. Router settings lo WPA3 (leda WPA2) select cheyyi, WPS off cheyyi
3. Default admin password marchi strong password pettu
4. Firmware update unda check cheyyi

## Result artham / Understanding the output

Output choosi problem unda leda decide cheyyi, tarvata fix cheyyi —
ade ethical hacking pani: **find -> report -> fix**.

## Tools list

Ee step tools anni: [01-tools.md](01-tools.md)
