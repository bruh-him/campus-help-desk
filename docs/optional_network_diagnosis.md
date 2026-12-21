# Optional challenge: page unavailable on a classmate's PC

1. **Connection:** Confirm both PCs are on the approved lab network. Check Wi-Fi/Ethernet and whether the network allows client-to-client access.
2. **IP:** On the host PC run `ipconfig` and identify the active adapter's IPv4 address. On the classmate's PC use `http://HOST_IPV4:8000`, replacing HOST_IPV4 with that address. `localhost` on their PC points to their own machine, not the host.
3. **Server:** Confirm the host is running `python -m http.server 8000` in the web project folder. Verify `http://localhost:8000` on the host. Check approved firewall/network rules for TCP port 8000 (do not disable the firewall; ask staff if blocked). Only use fictional files. Stop the server after the demo.
4. **HTTP:** Check browser Network. 200 means the resource loaded, 404 means the requested path is missing, and timeout/connection refused suggests a connection, firewall or server problem. Correct the specific path or network issue and retest.
