profile: `uv run -m cProfile -o profile.out sequential.py`

1. Sequential Image Downloader  
Request time 4.318587064743042  
Request time 1.0785019397735596  
Request time 3.855346441268921  
Total time: 9.252633333206177  

2. Concurrent Image Downloader using Threading  
Request time 4.264082908630371  
Request time 4.382498025894165  
Request time 6.169623374938965  
Total time: 6.1721906661987305  

3. Concurrent Image Downloader using Asyncio  
https://picsum.photos/5000 1.011115312576294  
https://picsum.photos/5000 3.8054041862487793  
https://picsum.photos/5000 4.020417213439941  
Total time: 4.02286171913147