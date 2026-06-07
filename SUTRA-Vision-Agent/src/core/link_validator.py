"""
Link Validator Module - Download Link Validation और Mirror Management
Links को validate करता है और mirror में fallback करता है
"""

import requests
import time
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
from datetime import datetime, timedelta
import json
from pathlib import Path

@dataclass
class LinkStatus:
    """Link status information"""
    url: str
    is_alive: bool
    status_code: Optional[int]
    response_time: float
    last_checked: str
    file_size: Optional[int]
    error_message: Optional[str] = None

class LinkValidator:
    """Links को validate करने के लिए class"""
    
    def __init__(self, cache_duration: int = 3600, timeout: int = 10):
        """
        Initialize LinkValidator
        Args:
            cache_duration: Cache को कितने seconds में expire करें
            timeout: Request timeout in seconds
        """
        self.cache_duration = cache_duration
        self.timeout = timeout
        self.cache_file = Path("cache/link_cache.json")
        self.cache = self._load_cache()
    
    def _load_cache(self) -> Dict:
        """Load cache from file"""
        if self.cache_file.exists():
            try:
                with open(self.cache_file, 'r') as f:
                    return json.load(f)
            except (json.JSONDecodeError, IOError):
                return {}
        return {}
    
    def _save_cache(self) -> None:
        """Save cache to file"""
        self.cache_file.parent.mkdir(exist_ok=True)
        with open(self.cache_file, 'w') as f:
            json.dump(self.cache, f)
    
    def _is_cache_valid(self, url: str) -> bool:
        """Check if cache entry is still valid"""
        if url not in self.cache:
            return False
        
        cached_time = datetime.fromisoformat(self.cache[url]['timestamp'])
        return datetime.now() - cached_time < timedelta(seconds=self.cache_duration)
    
    def check_link(self, url: str, use_cache: bool = True) -> LinkStatus:
        """
        Check if a download link is alive
        
        Args:
            url: URL to check
            use_cache: Use cache if available
        
        Returns:
            LinkStatus object
        """
        # Check cache
        if use_cache and self._is_cache_valid(url):
            return LinkStatus(**self.cache[url])
        
        try:
            # Use HEAD request पहले (faster)
            start_time = time.time()
            response = requests.head(
                url,
                allow_redirects=True,
                timeout=self.timeout,
                headers={'User-Agent': 'SUTRA-Vision-Agent/1.0'}
            )
            response_time = time.time() - start_time
            
            file_size = None
            if 'content-length' in response.headers:
                file_size = int(response.headers['content-length'])
            
            status = LinkStatus(
                url=url,
                is_alive=response.status_code < 400,
                status_code=response.status_code,
                response_time=response_time,
                last_checked=datetime.now().isoformat(),
                file_size=file_size
            )
            
        except requests.RequestException as e:
            status = LinkStatus(
                url=url,
                is_alive=False,
                status_code=None,
                response_time=0.0,
                last_checked=datetime.now().isoformat(),
                file_size=None,
                error_message=str(e)
            )
        
        # Cache the result
        self.cache[url] = status.__dict__
        self._save_cache()
        
        return status
    
    def find_working_mirror(self, mirrors: List[str]) -> Optional[str]:
        """
        Find first working mirror from list
        
        Args:
            mirrors: List of mirror URLs
        
        Returns:
            First working URL या None
        """
        for mirror in mirrors:
            status = self.check_link(mirror)
            if status.is_alive:
                return mirror
        
        return None
    
    def speed_test_mirrors(self, mirrors: List[str], 
                          sample_size: int = 1024 * 100) -> Dict[str, float]:
        """
        Test download speed of mirrors
        
        Args:
            mirrors: List of mirror URLs
            sample_size: Sample size in bytes for speed test
        
        Returns:
            Dictionary of {url: speed_mbps}
        """
        speeds = {}
        
        for mirror in mirrors:
            try:
                start_time = time.time()
                response = requests.get(
                    mirror,
                    timeout=self.timeout,
                    stream=True,
                    headers={'User-Agent': 'SUTRA-Vision-Agent/1.0'}
                )
                
                if response.status_code == 200:
                    downloaded = 0
                    for chunk in response.iter_content(chunk_size=8192):
                        downloaded += len(chunk)
                        if downloaded >= sample_size:
                            break
                    
                    elapsed_time = time.time() - start_time
                    speed_mbps = (downloaded * 8) / (elapsed_time * 1000000)
                    speeds[mirror] = speed_mbps
            
            except Exception as e:
                print(f"Speed test failed for {mirror}: {e}")
                speeds[mirror] = 0.0
        
        return speeds
    
    def get_fastest_mirror(self, mirrors: List[str]) -> Optional[str]:
        """
        Get fastest mirror
        
        Args:
            mirrors: List of mirror URLs
        
        Returns:
            Fastest mirror URL
        """
        speeds = self.speed_test_mirrors(mirrors)
        if not speeds:
            return None
        
        return max(speeds.items(), key=lambda x: x[1])[0]
    
    def validate_checksum(self, file_path: str, expected_checksum: str, 
                         checksum_type: str = 'sha256') -> bool:
        """
        Validate file checksum
        
        Args:
            file_path: Path to downloaded file
            expected_checksum: Expected checksum value
            checksum_type: Type of checksum (sha256, md5, sha1)
        
        Returns:
            True if checksum matches
        """
        import hashlib
        
        hash_func = getattr(hashlib, checksum_type)()
        
        try:
            with open(file_path, 'rb') as f:
                for chunk in iter(lambda: f.read(4096), b''):
                    hash_func.update(chunk)
            
            return hash_func.hexdigest().lower() == expected_checksum.lower()
        
        except Exception as e:
            print(f"Checksum validation error: {e}")
            return False


# Debug function
if __name__ == "__main__":
    validator = LinkValidator()
    
    # Test links
    test_urls = [
        "https://www.python.org/ftp/python/3.12.0/python-3.12.0-amd64.exe",
        "https://github.com/github/gitignore/raw/main/Python.gitignore"
    ]
    
    for url in test_urls:
        status = validator.check_link(url)
        print(f"URL: {url}")
        print(f"Alive: {status.is_alive}")
        print(f"Status Code: {status.status_code}")
        print(f"Response Time: {status.response_time:.2f}s")
        print("-" * 50)
