# SDN Network Utilization Monitor

## Problem Statement

This project implements a network utilization monitoring system using Software Defined Networking (SDN). The network topology is created using Mininet and controlled using a POX controller. The controller collects port statistics and monitors bandwidth usage across the network.

## Tools Used

* Ubuntu Linux
* Mininet
* POX Controller
* Python

## Network Topology

Single switch connected to three hosts.

```
h1 ----
        \
         s1 ---- POX Controller
        /
h2 ----
h3 ----
```

## Setup Instructions

Update system

```
sudo apt update
sudo apt upgrade
```

Install Mininet

```
sudo apt install mininet
```

Clone POX controller

```
git clone https://github.com/noxrepo/pox.git
```

Run controller

```
./pox.py misc.bandwidth_monitor
```

Start Mininet topology

```
sudo mn --topo single,3 --controller=remote
```

## Testing

Connectivity test

```
pingall
```

Bandwidth test

```
iperf
```

Flow table inspection

```
sudo ovs-ofctl dump-flows s1
```

## Expected Output

* Successful host connectivity
* Bandwidth statistics displayed
* Flow table entries installed in switch

## Proof of Execution

Screenshots are available in the screenshots folder.

## References

* https://mininet.org
* https://github.com/noxrepo/pox
# SDN Network Utilization Monitor

## Problem Statement

This project implements a network utilization monitoring system using Software Defined Networking (SDN). The network topology is created using Mininet and controlled using a POX controller. The controller collects port statistics and monitors bandwidth usage across the network.

## Tools Used

* Ubuntu Linux
* Mininet
* POX Controller
* Python

## Network Topology

Single switch connected to three hosts.

```
h1 ----
        \
         s1 ---- POX Controller
        /
h2 ----
h3 ----
```

## Setup Instructions

Update system

```
sudo apt update
sudo apt upgrade
```

Install Mininet

```
sudo apt install mininet
```

Clone POX controller

```
git clone https://github.com/noxrepo/pox.git
```

Run controller

```
./pox.py misc.bandwidth_monitor
```

Start Mininet topology

```
sudo mn --topo single,3 --controller=remote
```

## Testing

Connectivity test

```
pingall
```

Bandwidth test

```
iperf
```

Flow table inspection

```
sudo ovs-ofctl dump-flows s1
```

## Expected Output

* Successful host connectivity
* Bandwidth statistics displayed
* Flow table entries installed in switch

## Proof of Execution

Screenshots are available in the screenshots folder.

## References

* https://mininet.org
* https://github.com/noxrepo/pox
