# Phase 1: NSL-KDD Dataset Analysis

## NSL-KDD Dataset Overview

The NSL-KDD dataset is a cleaned and reduced version of the original KDDCup99 dataset, specifically designed for intrusion detection research. It was created to address the issues present in the original KDD dataset:

- **Original KDD problem**: Dataset contained many duplicate records (78% duplicates in training, 75% in testing), making it unsuitable for fair model evaluation
- **NSL-KDD solution**: Removed duplicate records and balanced the dataset for better ML model evaluation
- **Publication**: Created by the Canadian Institute for Cybersecurity (CIC) in 2009
- **Size**: ~125,000 training records and ~22,000 testing records
- **Features**: 41 feature columns + 1 label column (binary or multi-class)

## Data Composition

### Training Set (KDDTrain+.txt)
- 125,973 records
- Mix of normal and attack traffic
- Approximately 80% normal, 20% attack

### Test Set (KDDTest+.txt)
- 22,544 records
- Contains unseen attack types to test generalization
- Similar distribution to training set

## Attack Categories (Multi-class)

The NSL-KDD dataset classifies network traffic into the following categories:

### 1. **Normal Traffic**
- Regular, benign network activity
- Legitimate user connections
- Normal protocol usage

### 2. **Denial of Service (DoS)**
- Attacks that flood the target with traffic/requests
- Examples:
  - `back` - Denial of service attack (TCP connection)
  - `land` - Denial of service attack (spoofing)
  - `neptune` - SYN flood attack
  - `pod` - Ping of Death
  - `smurf` - ICMP flood attack
  - `teardrop` - IP fragmentation attack
- Goal: Make services unavailable

### 3. **Probe (Reconnaissance)**
- Scanning and reconnaissance attacks
- Attackers probe systems to find vulnerabilities
- Examples:
  - `ipsweep` - IP sweeping (scanning network for active hosts)
  - `nmap` - Network mapping and port scanning
  - `portsweep` - Port scanning
  - `satan` - Security Administration Tool for Analyzing Networks
- Goal: Information gathering, discovery of weak systems

### 4. **Root-to-Local (R2L)**
- Unauthorized access from a remote machine
- Attacker exploits vulnerabilities to gain local access
- Examples:
  - `ftp_write` - FTP write permission abuse
  - `guess_passwd` - Password guessing
  - `imap` - IMAP protocol exploitation
  - `phf` - CGI script vulnerability exploitation
  - `pop3u` - POP3 username vulnerability
  - `multihop` - Multi-hop exploit
  - `spy` - Spying/eavesdropping
  - `warezclient` - Illegal software distribution client
  - `warezmaster` - Illegal software distribution server
- Goal: Gain user-level or local machine access from remote location

### 5. **User-to-Root (U2R)**
- Privilege escalation attacks
- Attacker gains local access first, then escalates to root/admin
- Examples:
  - `buffer_overflow` - Buffer overflow exploitation
  - `loadmodule` - Kernel module loading
  - `perl` - Perl script exploitation
  - `rootkit` - Rootkit installation
  - `sqlattack` - SQL injection
  - `xterm` - X Window System exploitation
- Goal: Gain administrative/root privileges

## Dataset Features (41 features)

### Basic Features (Connection-level)
1. **duration** - Length of connection in seconds (0-58329)
2. **protocol_type** - Protocol type (tcp, udp, icmp)
3. **service** - Network service (http, ftp, smtp, etc.) - 70+ unique services
4. **flag** - Connection status flags (SF, S0, REJ, RSTO, etc.)
5. **src_bytes** - Bytes sent from source to destination
6. **dst_bytes** - Bytes sent from destination to source
7. **land** - 1 if connection is from/to same host/port; 0 otherwise

### Content Features (Packet-level)
8. **wrong_fragment** - Number of wrong fragments
9. **urgent** - Number of urgent packets
10. **hot** - Number of "hot" indicators in content (unusual packet characteristics)

### Time-based Features (Historical statistics)
11. **num_failed_logins** - Number of failed login attempts
12. **logged_in** - 1 if successfully logged in; 0 otherwise
13. **num_compromised** - Number of "compromised" conditions
14. **root_shell** - 1 if root shell is obtained; 0 otherwise
15. **su_attempted** - 1 if "su" command attempted; 0 otherwise
16. **num_root** - Number of root accesses
17. **num_file_creations** - Number of file creation operations
18. **num_shells** - Number of shell prompts
19. **num_access_files** - Number of operations on access control files
20. **num_outbound_cmds** - Number of outbound commands

### Traffic Features (Flow statistics from same source)
21. **is_host_login** - 1 if login is "host" login; 0 otherwise
22. **is_guest_login** - 1 if login is "guest" login; 0 otherwise
23. **count** - Number of connections to same destination host in past 2 seconds
24. **srv_count** - Number of connections to same service in past 2 seconds
25. **serror_rate** - Percentage of connections with SYN errors (0.0-1.0)
26. **srv_serror_rate** - Percentage of connections with SYN errors to same service (0.0-1.0)
27. **rerror_rate** - Percentage of connections with REJ errors (0.0-1.0)
28. **srv_rerror_rate** - Percentage of connections with REJ errors to same service (0.0-1.0)
29. **same_srv_rate** - Percentage of connections to same service as current connection (0.0-1.0)
30. **diff_srv_rate** - Percentage of connections to different services (0.0-1.0)
31. **srv_diff_host_rate** - Percentage of connections to different hosts on same service (0.0-1.0)

### Host-based Features (Flow statistics from destination host)
32. **dst_host_count** - Connections to same destination host in past 2 seconds
33. **dst_host_srv_count** - Connections to same service on destination host in past 2 seconds
34. **dst_host_same_srv_rate** - Percentage of connections to same service (0.0-1.0)
35. **dst_host_diff_srv_rate** - Percentage of connections to different services (0.0-1.0)
36. **dst_host_same_src_port_rate** - Percentage of connections from same source port (0.0-1.0)
37. **dst_host_srv_diff_host_rate** - Percentage of connections to different destination hosts on same service (0.0-1.0)
38. **dst_host_serror_rate** - Percentage of connections with SYN errors to destination host (0.0-1.0)
39. **dst_host_srv_serror_rate** - Percentage of connections with SYN errors to same service on destination host (0.0-1.0)
40. **dst_host_rerror_rate** - Percentage of connections with REJ errors to destination host (0.0-1.0)
41. **dst_host_srv_rerror_rate** - Percentage of connections with REJ errors to same service on destination host (0.0-1.0)

### Label (Target)
42. **label** - Type of connection: normal, back, buffer_overflow, ftp_write, guess_passwd, imap, ipsweep, land, loadmodule, multihop, neptune, nmap, null, perl, phf, pop3u, portsweep, rootkit, satan, smurf, spy, teardrop, warezclient, warezmaster, xterm

## Dataset Challenges & Considerations

### 1. **Class Imbalance**
- Dataset is imbalanced: ~80% normal, ~20% attacks
- Attack subcategories are further imbalanced (DoS >> U2R)
- Solution in preprocessing: Binary encoding (Normal vs Attack) reduces imbalance

### 2. **High Dimensionality**
- 41 features create a high-dimensional problem
- Some features are highly correlated
- Solution: Feature scaling and potential dimensionality reduction

### 3. **Mixed Data Types**
- Categorical features: protocol_type, service, flag
- Numerical features: duration, bytes, rates, counts
- Solution in preprocessing: OneHotEncoding for categorical, StandardScaler for numerical

### 4. **Unlabeled Features in Test Set**
- Original test set (KDDTest+.txt) has different attack distributions than training
- Contains unseen attack types to test model generalization
- Solution: Only use labeled data for training; validate on test set

### 5. **Temporal Nature of Features**
- Features like count, srv_count are time-windowed (2-second windows)
- Non-temporal models ignore the sequence nature
- Note: This implementation uses static ML models (not RNNs/LSTMs)

## Why NSL-KDD is Used in IDS Research

1. **Benchmark Standard**: Widely used for comparing IDS algorithms
2. **Realistic Dataset**: Represents actual network attack patterns
3. **Balanced**: Improved over original KDD99 with duplicate removal
4. **Multi-class**: Allows both binary (Normal vs Attack) and multi-class classification
5. **Public & Free**: Freely available for research and education
6. **Well-documented**: Extensive research papers explain features and results
7. **Reproducible**: Enables fair comparison across different IDS implementations

## Feature Engineering Insights

### High-Impact Features for Attack Detection:
- **Flag** - Connection status reveals abnormal terminations (attacks often abort suddenly)
- **Duration** - Attacks have different timing patterns
- **Number of failed logins** - High failed attempts indicate brute force
- **dst_host features** - Destination host behavior aggregates attack patterns
- **Rate features** - Abnormal error rates indicate attacks

### Low-Impact Features:
- **land** - Very rare (1 value), limited discrimination
- **is_host_login, is_guest_login** - Sparse features, mostly 0

## Statistics Summary

| Metric | Training | Testing |
|--------|----------|---------|
| Total Records | 125,973 | 22,544 |
| Normal | ~98,000 (78%) | ~17,700 (78%) |
| Attack | ~28,000 (22%) | ~4,844 (22%) |
| Features | 41 | 41 |
| Categorical Features | 3 | 3 |
| Numerical Features | 38 | 38 |

## Next Steps (Phase 2)

In preprocessing, we will:
1. Load the raw dataset
2. Assign column names
3. Encode categorical features (protocol_type, service, flag)
4. Scale numerical features to mean=0, std=1
5. Convert labels to binary (0=Normal, 1=Attack)
6. Split data into training and testing sets
7. Save preprocessing artifacts (encoder, scaler) for later use
