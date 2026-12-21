import os

print("Original Process ID:", os.getpid(), flush=True)

pid = os.fork()

if pid == 0:
    # Child process
    print("Child Process", flush=True)
    print("Child PID:", os.getpid(), flush=True)
    print("Parent PID:", os.getppid(), flush=True)

    print("Executing ls command using exec()", flush=True)
    os.execlp("ls", "ls")

else:
    # Parent process
    print("Parent Process", flush=True)
    print("Parent PID:", os.getpid(), flush=True)
    print("Child PID:", pid, flush=True)
    os.wait()
    print("Child process completed", flush=True)
