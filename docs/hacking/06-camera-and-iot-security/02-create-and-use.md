# Step 6: Camera + IoT Security (Own Devices) — Ela Create Cheyyali, Ela Use Cheyyali

> **Safety rule / Mukhyamaina rule:** Practice only on your own devices,
> your own network, lab apps, or CTFs. Permission lekunda vere valla
> system/camera/account meeda try cheyyadam crime. Ethical hacker ante
> permission tho test chesi, problem fix cheyyadaniki help chese vadu.

## Tool ela create chesam? / How was the tool created?

Camera check ki separate tool avsaram ledu: port scanner tho nee camera IP scan chesthe, open services telusthayi. Example: RTSP port 554 open undi + default password unte risk.

Kotta tool create cheyyali ante ade pattern:
1. `tools/` folder lo kotta Python file create cheyyi
2. `argparse` tho command-line options pettu (`--help` automatic ga vasthundi)
3. Python standard library matrame use cheyyi (install problems undavu)
4. `tests/test_tools.py` lo test add cheyyi
5. `docs/USAGE.md` lo usage rayi

## Tool ela use cheyyali? / How to use it (lab lo matrame)

1. Router app lo nee camera IP address telusuko (example: 192.168.1.50)
2. `python tools/port_scanner.py 192.168.1.50 --ports 80,443,554,8000,8080`
3. Camera app lo default password marchi strong password pettu
4. Firmware update cheyyi, avsaram leni remote access / P2P off cheyyi
5. Camera ni guest Wi-Fi lo pettadam inka safe

## Result artham / Understanding the output

Output choosi problem unda leda decide cheyyi, tarvata fix cheyyi —
ade ethical hacking pani: **find -> report -> fix**.

## Tools list

Ee step tools anni: [01-tools.md](01-tools.md)
