import subprocess, sys, time, resource
t0=time.time()
p=subprocess.run(sys.argv[1:])
dt=time.time()-t0
rss=resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss
print(f"MEASURED elapsed_s={dt:.1f} child_peak_rss_kb={rss} exit={p.returncode}")
sys.exit(p.returncode)
