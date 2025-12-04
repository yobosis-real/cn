import random

TOTAL_FRAMES = 20 
WINDOW_SIZE = 4 
LOSS_PROBABLITY = 0.15
TIMEOUT_TICKS =5 
SEED = 42

def simulate_gbn_with_time():
    random.seed(SEED)

    base=0
    time_now=0

    print(f"GBN Simulation: Total={TOTAL_FRAMES}, Window={WINDOW_SIZE}, Seed={SEED}")

    while base < TOTAL_FRAMES:
        end_of_window= min(base+WINDOW_SIZE,TOTAL_FRAMES)
        current_window= range(base,end_of_window)

        print(f"\n[t={time_now}] Current Window: {list(current_window)}")

        frame_sent_successfully = 0

        for frame in current_window:
            print(f"[t={time_now}] SEND frame {frame}" , end="")

            if random.random()< LOSS_PROBABLITY:
                print("(LOST)")
                time_now+=TIMEOUT_TICKS
                print(f"[t={time_now}] TIMEOUT! No ACK for {frame}.Resending window...")
                break

            else:
                print("(Delivered)")
                time_now +=1
                print(f"[t={time_now}] ACK for frame {frame} received")
                frame_sent_successfully +=1
                time_now+=1
            
            base+= frame_sent_successfully

        print(f"\nAll frames ACKed at t={time_now}.")

if __name__=="__main__":
    simulate_gbn_with_time()
