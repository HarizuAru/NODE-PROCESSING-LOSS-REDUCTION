import pandas as pd

# Box-Behnken Design for 3 factors, 3 levels
# Factors: A, B, C
# Standard matrix:
bbd_matrix = [
    [-1, -1, 0], [1, -1, 0], [-1, 1, 0], [1, 1, 0],
    [-1, 0, -1], [1, 0, -1], [-1, 0, 1], [1, 0, 1],
    [0, -1, -1], [0, 1, -1], [0, -1, 1], [0, 1, 1],
    [0, 0, 0], [0, 0, 0], [0, 0, 0]
]

def map_factor_levels(row):
    # Map Type (Factor 1)
    if row[0] == -1: type_name = "NAT"
    elif row[0] == 0: type_name = "Stateful Firewall"
    else: type_name = "IPsec VPN"
    
    # Map Encryption (Factor 2)
    if row[1] == -1: enc_name = "None"
    elif row[1] == 0: enc_name = "AES-128"
    else: enc_name = "AES-256"
    
    # Map Packet Size (Factor 3)
    if row[2] == -1: pkt_size = 64
    elif row[2] == 0: pkt_size = 512
    else: pkt_size = 1500
    
    return type_name, enc_name, pkt_size

def simulate_processing(row):
    type_level = row[0]
    enc_level = row[1]
    pkt_level = row[2]
    
    type_name, enc_name, pkt_size = map_factor_levels(row)
    
    # Base delay in microseconds based on Middlebox type
    # NAT: fastest, Firewall: medium, IPsec: slowest
    base_delays = {-1: 10.0, 0: 25.0, 1: 50.0}
    delay_us = base_delays[type_level]
    
    # Encryption overhead
    # Time to encrypt depends on packet size and cipher strength
    if enc_level == -1:
        enc_delay = 0.0
    elif enc_level == 0:
        enc_delay = 0.01 * pkt_size # AES-128
    else:
        enc_delay = 0.02 * pkt_size # AES-256
        
    delay_us += enc_delay
    
    # Apply mathematical penalty for heavy encryption (AES-256) with small packet size (64 bytes)
    # This simulates continuous cryptographic initiation overhead per packet
    # Penalty applies when enc_level == 1 and pkt_level == -1
    if enc_level == 1 and pkt_level == -1:
        # Massive penalty for setup overhead
        delay_us += 40.0
        
    # Maximum Throughput Capacity (Mbps)
    # Throughput = Packet Size (Bits) / Delay (Seconds)
    # Mbps = (Packet Size in bits) / (Delay in microseconds)
    pkt_size_bits = pkt_size * 8
    throughput_mbps = pkt_size_bits / delay_us
    
    return {
        "Factor1_Type": type_name,
        "Factor2_Encryption": enc_name,
        "Factor3_PacketSize": pkt_size,
        "Level_Type": type_level,
        "Level_Encryption": enc_level,
        "Level_PacketSize": pkt_level,
        "Delay_us": round(delay_us, 2),
        "Throughput_Mbps": round(throughput_mbps, 2)
    }

def main():
    results = []
    for i, row in enumerate(bbd_matrix):
        res = simulate_processing(row)
        res["Run"] = i + 1
        results.append(res)
        
    df = pd.DataFrame(results)
    
    # Reorder columns
    cols = ["Run", "Factor1_Type", "Factor2_Encryption", "Factor3_PacketSize", 
            "Level_Type", "Level_Encryption", "Level_PacketSize", 
            "Delay_us", "Throughput_Mbps"]
    df = df[cols]
    
    csv_file = "middlebox_latency_results.csv"
    df.to_csv(csv_file, index=False)
    print(f"Simulation complete. Results saved to {csv_file}")

if __name__ == "__main__":
    main()
