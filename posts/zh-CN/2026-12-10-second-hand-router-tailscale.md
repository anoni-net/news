---
title: 二手 5G 路由器里登录他人 Tailscale 网络的设置
description: 一位研究者在博客里写到，他买的二手 5G 路由器到货时已经登录别人的 Tailscale 网络，设置上让对方有机会经由它上网、连进他家的局域网。是否有人实际用过，作者自己也不知道。内容只有作者单方的记录。依作者的判断，恢复出厂设置应该能清掉别人的登录，固件内置的客户端程序却无法清除。用过这类服务的人卖出设备之前，也要把设备从自己的账号移除。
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
authors:
  - anoni-net
---

一位研究者 12 月 5 日在博客里写到，他买的二手 5G 路由器到货时已经登录一个陌生人的 Tailscale 网络，设置上让那个网络里的设备有机会经由它上网、连进他家的局域网。依作者的判断，这台的恢复出厂设置应该能清掉别人的登录，固件内置的客户端程序却无法清除。用过这类远程连接服务的人，卖出设备之前也要把设备从自己的账号移除。记录只来自作者一人、没有附截图，Hacker News 讨论区有人质疑内容的真实性，作者在讨论帖中回复内容属实。

Tailscale 是把多台设备连成私人网络（tailnet）的 VPN 服务，依作者从路由器读出的设置，这台路由器被设成出口节点。出口节点让网络里的其他设备经由它上网，作者写那些流量会从他的 SIM 卡与移动网络的 IP 送出。路由器也被设成子网路由，经过批准之后，那些设备就能连到作者家里的其他设备。连接还设成不会因为密钥到期而自动断线，Tailscale 默认每 180 天要重新验证一次。

作者认为 Tailscale 是卖家加上的，依据是路由器在网络里的名称被改成带着他的姓氏，加入的日期也跟作者第一次向卖家询问是同一天。卖家在回信中反问是什么 Tailscale，也说那不是他的电子邮件。有没有人实际用过这条连接，作者写自己不知道，只有网络的拥有者能从 Tailscale 那一端查到。

路由器原本是澳大利亚电信商 Telstra 的 5G Modem 2（Arcadyan AW1000 Ultra），原文里写这款机器在二手市场常被装上改过的固件转卖。固件里还有一个不需密码就能取得最高权限的远程登录服务（telnet），作者依防火墙规则判断 tailnet 里的人能直接连进来控制整台路由器。他也写分不清哪些问题是卖家加的、哪些是改装固件原本就有的。

## 导读观点 {#perspective}

路由器位在家中所有设备与互联网之间，上面的远程连接服务一旦由别人掌握，对方就有机会从家中网络的内侧连到每一台设备。依作者的描述，Tailscale 程序内置在这款机器固件里不能改动的一块，恢复出厂设置之后仍在。登录数据存在另一块可以写入的区域，作者判断重置应该会清掉。开机启动 telnet 的设置同样放在不能改动的那一块，重置可能也无法清除 telnet。

作者给同款机器的买家列了一组用命令行检查的步骤。发现登录的是别人的账号时，他建议先保存设置的输出，再退出登录、停用 Tailscale 与 telnet、更改管理员密码。他也写这些步骤只关掉他注意到的入口，真正的解法是换掉固件。有些路由器可以换成 OpenWrt 这类开源固件，但 AW1000 Ultra 到 12 月 6 日不在 OpenWrt 的支持范围，作者也提醒这台更换固件失败时可能无法开机。

买方退出登录之后，路由器要重新验证才能再连上那个 tailnet。节点要从 tailnet 移除则只有对方的管理员能操作，买方能做的是切断自己这一端。从管理页面移除的设备会立刻失去连接，只卸载客户端则不会让设备离开 tailnet。照这点推想，用过 Tailscale 的人卖出设备之前要先移除它，否则没重置就卖出的设备可能让买方连进卖方的 tailnet。

装过来路不明固件的二手路由器，固件可能被改过，一般用户也无法自行检查。因此不建议直接把它当成家里的主要路由器。打算自行换成开源固件的人，买之前可以先查 OpenWrt 的支持列表。
