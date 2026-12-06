---
title: A second-hand 5G router with a stranger's Tailscale login still active
short_title: Second-hand router with a Tailscale login
description: A researcher wrote on his blog that the second-hand 5G router he bought arrived logged into someone else's Tailscale network, configured so that the other side could use it to reach the internet and get into his home network. The author himself does not know whether anyone actually did, and the account comes from him alone. In his assessment, a factory reset should clear the other person's login, but not the client program built into the firmware. Anyone who has used this kind of service should also remove a device from their own account before selling it.
meta_description: A second-hand 5G router arrived logged into a stranger's Tailscale network. What a factory reset may not clear, and what buyers and sellers can do.
date: 2026-12-10T00:00:00+08:00
slug: second-hand-router-tailscale
categories: [security]
sources:
  - title: My second-hand 5G router came with a Tailscale backdoor named after me
    url: https://blog.euhe.eu/posts/second-hand-router-backdoor/
    publisher: euhe.eu
    date: 2026-12-05
  - title: My second-hand 5G router came with a Tailscale backdoor named after me
    url: https://news.ycombinator.com/item?id=50772179
    publisher: Hacker News
    date: 2026-12-05
  - title: Exit nodes
    url: https://tailscale.com/docs/features/exit-nodes
    publisher: Tailscale
  - title: Subnet routers
    url: https://tailscale.com/docs/features/subnet-routers
    publisher: Tailscale
  - title: Key expiry
    url: https://tailscale.com/docs/features/access-control/key-expiry
    publisher: Tailscale
  - title: Tailscale CLI
    url: https://tailscale.com/docs/reference/tailscale-cli
    publisher: Tailscale
  - title: Remove a device
    url: https://tailscale.com/docs/features/access-control/device-management/how-to/remove
    publisher: Tailscale
  - title: Arcadyan / Astoria AW1000
    url: https://openwrt.org/toh/arcadyan/astoria/aw1000
    publisher: OpenWrt Wiki
  - title: 香港家用路由器的保安問題
    url: https://www.hkcert.org/tc/blog/security-of-hong-kong-home-routers
    publisher: HKCERT
    date: 2015-05-29
authors:
  - anoni-net
---

A researcher wrote on his blog on 5 December that the second-hand 5G router he bought arrived logged into a stranger's Tailscale network, configured in a way that could let devices on that network use it to reach the internet and get into his home network. In the author's assessment, a factory reset on this unit should clear the other person's login, but not the client program built into the firmware. Anyone who has used this kind of remote access service should also remove a device from their own account before selling it. The account comes from the author alone and includes no screenshots; a commenter on Hacker News questioned whether it was genuine, and the author replied in the thread that it was true.

Tailscale is a VPN service that links several devices into a private network, called a tailnet. Going by the settings the author read from the router, it had been set up as an exit node, which lets other devices on the network send their internet traffic through it and out through his SIM card and mobile IP address. The router was also set up as a subnet router, so that, once the routes are approved, those devices can reach the other equipment in his home. The connection was also configured not to drop when its key expires, whereas Tailscale by default requires devices to re-authenticate every 180 days.

The author believes the seller added Tailscale, because the router's name on the network had been changed to include the author's surname, and it joined the network on the same day the author first contacted the seller. In his reply, the seller asked what Tailscale was and said the email address was not his. By the author's own account, he does not know whether anyone actually used the connection, and only the owner of the network could find that out from Tailscale's side.

The router was originally sold by the Australian carrier Telstra as the 5G Modem 2 (Arcadyan AW1000 Ultra), and according to the post, this model is often reflashed with modified firmware and resold on the second-hand market. The firmware also runs a remote login service (telnet) that grants the highest level of access without a password, and from the firewall rules the author concluded that anyone on the tailnet could connect directly and take control of the whole router. He also says he cannot tell which problems the seller added and which came with the modified firmware.

## Perspective {#perspective}

A router sits between every device in a home and the internet, so whoever controls a remote access service on it may be able to reach each of those devices from inside the home network. According to the author, the Tailscale program on this model is built into a part of the firmware that cannot be modified, and it is still there after a factory reset. The login data is stored in a separate writable area, which the author judged a reset should clear. The setting that starts telnet at boot is also in the unmodifiable part, so going by that, a reset may not remove telnet either.

The author lists a set of command-line checks for buyers of the same model. If the login turns out to belong to someone else's account, he recommends first saving the output of the configuration, then logging out, disabling Tailscale and telnet, and changing the administrator password. He also writes that these steps only close the entry points he noticed, and that the real fix is replacing the firmware. Some routers can be switched to open-source firmware such as OpenWrt, but as of 6 December the AW1000 Ultra is not among the devices OpenWrt supports, and the author warns that a failed firmware replacement on this unit may leave it unable to boot.

Once the buyer logs out, the router has to be re-authenticated before it can rejoin that tailnet. Removing the node from the tailnet can only be done by the other side's administrators, so what a buyer can do is cut off their own end. A device removed from the admin console loses its connection immediately, while uninstalling the client alone does not take the device off the tailnet. It follows that anyone who has used Tailscale should remove a device before selling it; otherwise, a device sold without a reset could let the buyer into the seller's tailnet.

Some of the precautions for any home router also apply to a second-hand one. A 2015 study of home routers by the Hong Kong Computer Emergency Response Team Coordination Centre (HKCERT) recommends changing the factory password and switching off unneeded services, VPNs among them, though it does not cover second-hand units or resetting before sale. The same study warns against installing open-source firmware without sufficient knowledge, having found that some versions of the open-source firmware DD-WRT opened remote logins to the internet by default.

Firmware of unknown origin on a second-hand router may have been modified, and ordinary users have no way to inspect it themselves. For both reasons, it is not advisable to make such a router the main one at home straight away. Anyone planning to switch to open-source firmware can check OpenWrt's list of supported devices before buying.
