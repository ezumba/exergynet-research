# Stock NVIDIA Driver Restoration SOP

## Purpose
This Standard Operating Procedure (SOP) defines the verified procedure to cleanly tear down `nvdriver` (`nvidia_rs` kernel modules and host configuration) and restore the stock NVIDIA kernel driver stack on `EDT_BENCH_010` hosts.

## Automation Script
- Script: `scripts/restore_stock_nvidia.sh`
- Teardown source: `repos/nvdriver/uninstall.sh`
- Ordering contract: `repos/nvdriver/tests/offline/test_uninstall_unbind_order.py`

## Procedure

### 1. Pre-Swap Backup Capture
Before modifying kernel modules or host configuration, capture the current system state into a timestamped backup directory:
- `uname -r` (active kernel release)
- `lsmod` (loaded kernel modules)
- `dkms status` (DKMS module registration)
- `nvidia-smi -q` (current GPU/driver state, if available)
- `/etc/modprobe.d` archive/copy
- `grub-editenv list` (GRUB environment state)
- Record whether `nvidia-persistenced` was active (`systemctl is-active nvidia-persistenced`) so it can be restored if needed.

### 2. Clean Teardown of `nvdriver`
Run `REMOVE_FIRMWARE=1 ./uninstall.sh` from `repos/nvdriver`:
1. Stop `nvidia-persistenced` and `nvdriver-devnodes.service`.
2. Unmount any `/dev/nvidia*` bind mounts (`/dev/nvidia[0-9]*`, `/dev/nvidiactl`, `/dev/nvidia-uvm`, `/dev/nvidia-modeset`) and remove regular-file placeholders.
3. Unload dependent `nvdriver` modules in dependency order:
   - `nvidia_rs_drm`
   - `nvidia_rs_modeset`
   - `nvidia_rs_peermem`
   - `nvidia_rs_modeset_bridge`
   - `nvidia_rs_uvm_bridge`
4. Verify `fuser` works (`/dev/null` check) and no open `/dev/nvidia*` clients exist.
5. Unbind all PCI devices from `/sys/bus/pci/drivers/nvidia_rs/unbind` before removing `nvidia_rs`, then `rmmod nvidia_rs`.
   - If `rmmod nvidia_rs` fails (e.g. `refcnt > 0`), `uninstall.sh` rebinds the GPUs and logs `cat /sys/module/nvidia_rs/refcnt`; a reboot is required to complete teardown.
6. Remove `nvdriver` modules (`/lib/modules/*/updates/nvdriver`) and run `depmod -a`.
7. Remove host configuration:
   - `/etc/modprobe.d/nvdriver.conf`
   - `/etc/modules-load.d/nvdriver.conf`
   - `/etc/udev/rules.d/70-nvdriver.rules`
   - `/etc/systemd/system/nvdriver-devnodes.service`
   - `/usr/local/sbin/nvdriver-bind-dev-nodes`
   - `/usr/local/sbin/nvdriver-cdi-patch`
   - `/etc/systemd/system/nvidia-cdi-refresh.service.d/10-nvdriver-dev-char.conf`
8. Reload `systemd` daemon and `udevadm control --reload-rules`, and remove `/lib/firmware/nvidia-rs` (`REMOVE_FIRMWARE=1`).

### 3. Restore Stock NVIDIA Kernel Modules
1. Verify stock `nvidia` module availability via `modinfo nvidia`. If missing, reinstall the stock driver package (`sudo apt-get install --reinstall -y <nvidia-driver-pkg>`).
2. Rebuild initramfs (`sudo update-initramfs -u`) so the removed `nvdriver` blacklist is no longer baked into initramfs.
3. Load stock kernel modules:
   ```bash
   sudo modprobe nvidia nvidia_uvm nvidia_modeset nvidia_drm
   ```
4. If `nvidia-persistenced` was previously active, start it:
   ```bash
   sudo systemctl start nvidia-persistenced
   ```

### 4. Post-Restoration Verification & Reboot Fallback
1. Check `lsmod | grep nvidia` to confirm stock `nvidia` modules are loaded and `nvidia_rs*` modules are absent.
2. Run `nvidia-smi -q` to verify GPU visibility and driver health.
3. Run `t4_native_bench_v2` sanity execution to confirm compute/runtime functionality.
4. **Reboot Fallback:** If `nvidia_rs` remained loaded (`refcnt > 0`) or `modprobe nvidia` cannot bind the GPUs, schedule/perform a system reboot (`sudo reboot`) and re-run step 4 after boot.
