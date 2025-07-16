# Home Work. Lesson 1.
## Delay impact
To add a delay in the response, add a query parameter to the URL: `delay={number}`.

![Result](./docs/home-work/delay-impact.png)

## VPN vs. no-VPN route to your server
VPN is not used for local requests

![Result](./docs/home-work/traceroute.png)

## VPN effect on example.com
- [example without VPN](./docs/home-work/tracerouter-example.txt)
- [example with VPN](./docs/home-work/tracerouter-example-vpn.txt)

We can see that in the first case, the request goes through ISP infrastructure (185.140.245.197), while in the second case, the request is tunneled to the VPN server (10.5.0.1). After that, the traffic follows completely different routes to the destination.