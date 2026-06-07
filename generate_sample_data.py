#!/usr/bin/env python3
"""
Generate synthetic NSL-KDD sample data for quick testing.
This creates smaller representative datasets for development/testing.
"""

import numpy as np
import pandas as pd
from pathlib import Path

DATASET_DIR = Path('dataset')
DATASET_DIR.mkdir(parents=True, exist_ok=True)

# Dataset column configuration
COLUMN_NAMES = [
    'duration', 'protocol_type', 'service', 'flag', 'src_bytes', 'dst_bytes',
    'land', 'wrong_fragment', 'urgent', 'hot', 'num_failed_logins',
    'logged_in', 'num_compromised', 'root_shell', 'su_attempted', 'num_root',
    'num_file_creations', 'num_shells', 'num_access_files', 'num_outbound_cmds',
    'is_host_login', 'is_guest_login', 'count', 'srv_count', 'serror_rate',
    'srv_serror_rate', 'rerror_rate', 'srv_rerror_rate', 'same_srv_rate',
    'diff_srv_rate', 'srv_diff_host_rate', 'dst_host_count', 'dst_host_srv_count',
    'dst_host_same_srv_rate', 'dst_host_diff_srv_rate', 'dst_host_same_src_port_rate',
    'dst_host_srv_diff_host_rate', 'dst_host_serror_rate', 'dst_host_srv_serror_rate',
    'dst_host_rerror_rate', 'dst_host_srv_rerror_rate', 'label'
]

PROTOCOLS = ['tcp', 'udp', 'icmp']
SERVICES = ['http', 'ftp', 'smtp', 'ssh', 'telnet', 'dns', 'pop3', 'sunrpc']
FLAGS = ['SF', 'S0', 'REJ', 'RSTO', 'RSTOS0', 'RSTR', 'S1', 'S2', 'S3', 'OTH']
ATTACK_TYPES = ['back', 'buffer_overflow', 'ftp_write', 'guess_passwd', 'neptune', 
                'nmap', 'pod', 'portsweep', 'smurf', 'teardrop', 'satan', 'ipsweep']

def generate_normal_record():
    """Generate a normal traffic record."""
    return {
        'duration': np.random.randint(0, 3600),
        'protocol_type': np.random.choice(PROTOCOLS),
        'service': np.random.choice(SERVICES),
        'flag': 'SF',  # SF = SYN-ACK (normal completion)
        'src_bytes': np.random.randint(0, 10000),
        'dst_bytes': np.random.randint(0, 10000),
        'land': 0,
        'wrong_fragment': 0,
        'urgent': 0,
        'hot': 0,
        'num_failed_logins': 0,
        'logged_in': np.random.randint(0, 2),
        'num_compromised': 0,
        'root_shell': 0,
        'su_attempted': 0,
        'num_root': 0,
        'num_file_creations': 0,
        'num_shells': 0,
        'num_access_files': 0,
        'num_outbound_cmds': 0,
        'is_host_login': 0,
        'is_guest_login': 0,
        'count': np.random.randint(1, 100),
        'srv_count': np.random.randint(1, 100),
        'serror_rate': np.random.uniform(0, 0.1),
        'srv_serror_rate': np.random.uniform(0, 0.1),
        'rerror_rate': np.random.uniform(0, 0.1),
        'srv_rerror_rate': np.random.uniform(0, 0.1),
        'same_srv_rate': np.random.uniform(0.5, 1.0),
        'diff_srv_rate': np.random.uniform(0, 0.5),
        'srv_diff_host_rate': np.random.uniform(0, 0.5),
        'dst_host_count': np.random.randint(1, 200),
        'dst_host_srv_count': np.random.randint(1, 200),
        'dst_host_same_srv_rate': np.random.uniform(0.5, 1.0),
        'dst_host_diff_srv_rate': np.random.uniform(0, 0.5),
        'dst_host_same_src_port_rate': np.random.uniform(0.5, 1.0),
        'dst_host_srv_diff_host_rate': np.random.uniform(0, 0.5),
        'dst_host_serror_rate': np.random.uniform(0, 0.1),
        'dst_host_srv_serror_rate': np.random.uniform(0, 0.1),
        'dst_host_rerror_rate': np.random.uniform(0, 0.1),
        'dst_host_srv_rerror_rate': np.random.uniform(0, 0.1),
        'label': 'normal'
    }

def generate_attack_record():
    """Generate an attack traffic record."""
    attack = np.random.choice(ATTACK_TYPES)
    
    record = {
        'duration': np.random.randint(0, 3600),
        'protocol_type': np.random.choice(PROTOCOLS),
        'service': np.random.choice(SERVICES),
        'flag': np.random.choice(['S0', 'REJ', 'RSTO']),  # Abnormal flags
        'src_bytes': np.random.randint(0, 50000),
        'dst_bytes': np.random.randint(0, 50000),
        'land': np.random.randint(0, 2),
        'wrong_fragment': np.random.randint(0, 5),
        'urgent': np.random.randint(0, 10),
        'hot': np.random.randint(0, 20),
        'num_failed_logins': np.random.randint(0, 50),
        'logged_in': 0,
        'num_compromised': np.random.randint(0, 20),
        'root_shell': np.random.randint(0, 2),
        'su_attempted': np.random.randint(0, 2),
        'num_root': np.random.randint(0, 20),
        'num_file_creations': np.random.randint(0, 20),
        'num_shells': np.random.randint(0, 20),
        'num_access_files': np.random.randint(0, 20),
        'num_outbound_cmds': np.random.randint(0, 20),
        'is_host_login': 0,
        'is_guest_login': 0,
        'count': np.random.randint(1, 500),  # Higher counts for attacks
        'srv_count': np.random.randint(1, 500),
        'serror_rate': np.random.uniform(0.3, 1.0),  # High error rates
        'srv_serror_rate': np.random.uniform(0.3, 1.0),
        'rerror_rate': np.random.uniform(0.3, 1.0),
        'srv_rerror_rate': np.random.uniform(0.3, 1.0),
        'same_srv_rate': np.random.uniform(0, 0.5),
        'diff_srv_rate': np.random.uniform(0.5, 1.0),
        'srv_diff_host_rate': np.random.uniform(0.5, 1.0),
        'dst_host_count': np.random.randint(50, 500),  # Many connections
        'dst_host_srv_count': np.random.randint(50, 500),
        'dst_host_same_srv_rate': np.random.uniform(0, 0.5),
        'dst_host_diff_srv_rate': np.random.uniform(0.5, 1.0),
        'dst_host_same_src_port_rate': np.random.uniform(0, 0.5),
        'dst_host_srv_diff_host_rate': np.random.uniform(0.5, 1.0),
        'dst_host_serror_rate': np.random.uniform(0.3, 1.0),
        'dst_host_srv_serror_rate': np.random.uniform(0.3, 1.0),
        'dst_host_rerror_rate': np.random.uniform(0.3, 1.0),
        'dst_host_srv_rerror_rate': np.random.uniform(0.3, 1.0),
        'label': attack
    }
    
    return record

def generate_dataset(num_normal=8000, num_attack=2000):
    """Generate a balanced dataset."""
    records = []
    
    # Generate normal records
    print(f"Generating {num_normal} normal records...")
    for _ in range(num_normal):
        records.append(generate_normal_record())
    
    # Generate attack records
    print(f"Generating {num_attack} attack records...")
    for _ in range(num_attack):
        records.append(generate_attack_record())
    
    # Shuffle and convert to DataFrame
    np.random.shuffle(records)
    df = pd.DataFrame(records)
    
    return df[COLUMN_NAMES]

def main():
    print("NSL-KDD Sample Dataset Generator")
    print("=================================\n")
    
    train_path = DATASET_DIR / 'KDDTrain+.txt'
    test_path = DATASET_DIR / 'KDDTest+.txt'
    
    # Generate training set
    if not train_path.exists():
        print("Generating training dataset...")
        train_df = generate_dataset(num_normal=8000, num_attack=2000)
        train_df.to_csv(train_path, header=False, index=False)
        print(f"✓ Saved {len(train_df)} training records to {train_path}\n")
    else:
        print(f"✓ {train_path} already exists. Skipping.\n")
    
    # Generate test set
    if not test_path.exists():
        print("Generating test dataset...")
        test_df = generate_dataset(num_normal=1400, num_attack=400)
        test_df.to_csv(test_path, header=False, index=False)
        print(f"✓ Saved {len(test_df)} test records to {test_path}\n")
    else:
        print(f"✓ {test_path} already exists. Skipping.\n")
    
    print("✓ Sample dataset generation complete!")

if __name__ == '__main__':
    main()
