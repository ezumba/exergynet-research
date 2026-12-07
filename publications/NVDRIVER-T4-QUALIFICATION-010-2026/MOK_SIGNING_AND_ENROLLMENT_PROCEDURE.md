# MOK Signing and Enrollment Procedure (Ubuntu 24.04 + Azure TrustedLaunch)

This procedure enables kernel module signing for `nvdriver` on Ubuntu 24.04 Azure TrustedLaunch VMs **without weakening or disabling Secure Boot**.

---

## 1. Generate MOK Keypair

Generate a Machine Owner Key (MOK) keypair (or use Ubuntu's `update-secureboot-policy --new-key`):

```bash
sudo mkdir -p /var/lib/shim-signed/mok
sudo openssl req -new -x509 -newkey rsa:2048 \
  -keyout /var/lib/shim-signed/mok/MOK.priv \
  -outform DER -out /var/lib/shim-signed/mok/MOK.der \
  -nodes -days 36500 -subj "/CN=nvdriver MOK/"
sudo chmod 600 /var/lib/shim-signed/mok/MOK.priv
```

---

## 2. Import MOK into UEFI Firmware Queue

```bash
sudo mokutil --import /var/lib/shim-signed/mok/MOK.der
```

Enter a one-time enrollment password when prompted.

---

## 3. Interactive MokManager Enrollment via Azure Serial Console

1. Ensure **Azure Boot Diagnostics** is enabled on the VM.
2. Reboot the VM:
   ```bash
   sudo reboot
   ```
3. Connect to the interactive serial console:
   ```bash
   az serial-console connect -g <RESOURCE_GROUP> -n <VM_NAME>
   ```
4. In the blue **MokManager** UEFI menu:
   - Select **Enroll MOK**
   - Select **Continue**
   - Select **Yes**
   - Enter the one-time password set during `mokutil --import`
   - Select **Reboot**

5. After reboot, verify enrollment:
   ```bash
   mokutil --test-key /var/lib/shim-signed/mok/MOK.der
   ```
   Expected output: `/var/lib/shim-signed/mok/MOK.der is already enrolled`.

---

## 4. `sign-file` SHA-256 Verification

`install.sh` (lines 169–172) signs each `.ko` module using the kernel's `sign-file` utility:

```bash
sudo /usr/src/linux-headers-$(uname -r)/scripts/sign-file sha256 \
  /var/lib/shim-signed/mok/MOK.priv \
  /var/lib/shim-signed/mok/MOK.der \
  <module.ko>

modinfo -F signer <module.ko>
```

Confirm `modinfo -F signer` outputs the MOK CN (`nvdriver MOK`) for all 6 `.ko` modules.

---

## 5. `580.178.04` `gsp_tu10x.bin` Extraction Check

Before loading `nvdriver` on Tesla T4 (TU104), verify that genuine `580.178.04` GSP firmware is present and **do not** copy `595`/`620` blobs into `/lib/firmware/nvidia/580.178.04/`:

```bash
ls -la /lib/firmware/nvidia/580.178.04/gsp_tu10x.bin
```

If missing, extract `gsp_tu10x.bin` from `NVIDIA-Linux-x86_64-580.178.04.run`:

```bash
sh NVIDIA-Linux-x86_64-580.178.04.run --extract-only --target /tmp/nv580
sudo install -d -m 0755 /lib/firmware/nvidia/580.178.04
sudo install -m 0644 /tmp/nv580/firmware/gsp_tu10x.bin /lib/firmware/nvidia/580.178.04/gsp_tu10x.bin
```
