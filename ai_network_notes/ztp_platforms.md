# Project 00 · SONiC and Cumulus Linux provisioning

## SONiC · JSON-driven workflow

1. **Boot and discover.** On a fresh switch without /etc/sonic/config_db.json, the ZTP service starts discovery if enabled. In this DHCPv4 flow, option 77 identifies the client as SONiC-ZTP.
2. **Fetch the manifest.** The DHCP server returns option 67 with the URL of ztp.json. Use HTTP or HTTPS in this example. Check the target build before selecting another transport such as TFTP.
3. **Run the manifest in order.** SONiC sorts section names lexically. Prefix them with numbers, for example 01-firmware, 02-configdb-json and 03-provisioning-script. A firmware section can change the image and reboot before provisioning resumes. ConfigDB downloads and loads the switch configuration. A custom plugin can run post-install steps.
4. **Verify and complete.** Verify ZTP reports success, the intended ConfigDB is saved and management is reachable after any reload. A completed workflow stays stopped on later boots unless explicitly restarted.

Place the directive in the DHCP policy that matches the SONiC lab clients.

```conf
option bootfile-name "https://provisioning.example/sonic/ztp.json";
```

- [SONiC ZTP architecture and JSON schema](https://github.com/sonic-net/SONiC/blob/master/doc/ztp/ztp.md)
- [SONiC DHCP discovery walkthrough](https://developer.cisco.com/docs/sonic/ztp/)
- [Enterprise SONiC ZTP walkthrough](https://stordis.com/zero-touch-provisioning-in-enterprise-sonic/)

## Cumulus Linux · Script-driven workflow

1. **Boot and discover.** On first boot, eth0 sends a DHCP request with vendor class option 60. The documented x86 value is cumulus-linux x86_64.
2. **Fetch the script.** The DHCP server returns option 239 (cumulus-provision-url) with the provisioning script URL. The HTTP request includes CUMULUS-SERIAL, CUMULUS-PRODUCTNAME, CUMULUS-BASE-MAC and CUMULUS-MGMT-MAC. A provisioning server can use these fields to select the payload for a switch.
3. **Validate and run.** Cumulus looks for CUMULUS-AUTOPROVISIONING in the downloaded script. With a supported interpreter, it runs the script as root.
4. **Verify and complete.** A script exit code of 0 marks the normal workflow successful. Use sudo ztp -s to check the result and confirm management reachability. If the script fails, check the system log for the download, marker and exit status.

Declare option 239 globally in ISC DHCP and set its value in the policy for the Cumulus lab clients.

```conf
option cumulus-provision-url code 239 = text;
# In the matching Cumulus client scope:
option cumulus-provision-url "https://provisioning.example/cumulus/bootstrap.sh";
```

- [NVIDIA Cumulus Linux 4.4 ZTP guide and script examples](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-44/Installation-Management/Zero-Touch-Provisioning-ZTP/)
