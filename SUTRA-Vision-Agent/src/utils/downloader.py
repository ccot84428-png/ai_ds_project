"""
Downloader Module - Smart Download Management with Resume & Checksum Verification
Downloads को manage करता है with progress, resume, और verification
"""

import os
import requests
from pathlib import Path
from typing import Optional, Callable, Dict
from dataclasses import dataclass
import time
from threading import Thread
from concurrent.futures import ThreadPoolExecutor, as_completed
import hashlib

@dataclass
class DownloadProgress:
    """Download progress information"""
    total_bytes: int
    downloaded_bytes: int
    percent: float
    speed_mbps: float
    eta_seconds: int
    status: str

class Downloader:
    """Download management class"""
    
    def __init__(self, output_dir: str = "downloads", max_workers: int = 3):
        """
        Initialize Downloader
        
        Args:
            output_dir: Output directory for downloads
            max_workers: Maximum concurrent downloads
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        self.max_workers = max_workers
        self.downloads: Dict[str, Dict] = {}
    
    def download(
        self,
        url: str,
        filename: Optional[str] = None,
        progress_callback: Optional[Callable] = None,
        chunk_size: int = 8192,
        resume: bool = True,
        verify_checksum: Optional[Dict[str, str]] = None
    ) -> bool:
        """
        Download file with progress tracking and resume support
        
        Args:
            url: Download URL
            filename: Output filename (auto-detect if None)
            progress_callback: Callback function for progress updates
            chunk_size: Chunk size in bytes
            resume: Support resume on interrupted downloads
            verify_checksum: {'type': 'sha256', 'value': 'xxx'}
        
        Returns:
            True if successful
        """
        if filename is None:
            filename = url.split('/')[-1]
        
        file_path = self.output_dir / filename
        temp_path = Path(str(file_path) + '.tmp')
        
        # Get file size and check resume support
        try:
            head_response = requests.head(url, timeout=10, allow_redirects=True)
            total_size = int(head_response.headers.get('content-length', 0))
            supports_resume = 'accept-ranges' in head_response.headers
        except Exception as e:
            print(f"Error getting file info: {e}")
            return False
        
        # Determine starting position
        resume_header = {}
        if resume and supports_resume and temp_path.exists():
            downloaded_size = temp_path.stat().st_size
            if downloaded_size < total_size:
                resume_header = {'Range': f'bytes={downloaded_size}-'}
                print(f"Resuming download from {downloaded_size} bytes")
            elif downloaded_size == total_size:
                print(f"File already downloaded: {filename}")
                return self._verify_and_finalize(file_path, temp_path, verify_checksum)
        
        # Download file
        try:
            start_time = time.time()
            downloaded = 0 if not temp_path.exists() else temp_path.stat().st_size
            
            response = requests.get(
                url,
                headers=resume_header,
                stream=True,
                timeout=30,
                allow_redirects=True
            )
            response.raise_for_status()
            
            mode = 'ab' if resume_header and temp_path.exists() else 'wb'
            
            with open(temp_path, mode) as f:
                for chunk in response.iter_content(chunk_size=chunk_size):
                    if chunk:
                        f.write(chunk)
                        downloaded += len(chunk)
                        
                        if progress_callback:
                            elapsed = time.time() - start_time
                            speed = (downloaded * 8) / (elapsed * 1000000) if elapsed > 0 else 0
                            percent = (downloaded / total_size * 100) if total_size > 0 else 0
                            eta = (total_size - downloaded) / (downloaded / elapsed) if elapsed > 0 and downloaded > 0 else 0
                            
                            progress = DownloadProgress(
                                total_bytes=total_size,
                                downloaded_bytes=downloaded,
                                percent=percent,
                                speed_mbps=speed,
                                eta_seconds=int(eta),
                                status="Downloading"
                            )
                            progress_callback(progress)
            
            return self._verify_and_finalize(file_path, temp_path, verify_checksum)
        
        except Exception as e:
            print(f"Download error: {e}")
            return False
    
    def _verify_and_finalize(
        self,
        file_path: Path,
        temp_path: Path,
        verify_checksum: Optional[Dict[str, str]]
    ) -> bool:
        """
        Verify checksum and move to final location
        
        Args:
            file_path: Final file path
            temp_path: Temporary file path
            verify_checksum: Checksum verification info
        
        Returns:
            True if successful
        """
        try:
            # Verify checksum if provided
            if verify_checksum:
                checksum_type = verify_checksum.get('type', 'sha256')
                expected = verify_checksum.get('value')
                
                if expected:
                    actual = self._calculate_checksum(temp_path, checksum_type)
                    if actual.lower() != expected.lower():
                        print(f"Checksum verification failed!")
                        return False
                    print(f"✓ Checksum verified")
            
            # Move to final location
            if file_path.exists():
                file_path.unlink()
            temp_path.rename(file_path)
            
            print(f"✓ Download complete: {file_path}")
            return True
        
        except Exception as e:
            print(f"Finalization error: {e}")
            return False
    
    @staticmethod
    def _calculate_checksum(file_path: Path, hash_type: str = 'sha256') -> str:
        """Calculate file checksum"""
        hash_func = hashlib.new(hash_type)
        
        with open(file_path, 'rb') as f:
            for chunk in iter(lambda: f.read(4096), b''):
                hash_func.update(chunk)
        
        return hash_func.hexdigest()
    
    def multi_download(
        self,
        downloads: list,
        progress_callback: Optional[Callable] = None
    ) -> Dict[str, bool]:
        """
        Download multiple files concurrently
        
        Args:
            downloads: List of dicts with 'url', 'filename', 'checksum'
            progress_callback: Progress callback
        
        Returns:
            Dictionary of {filename: success}
        """
        results = {}
        
        with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            futures = {}
            
            for item in downloads:
                future = executor.submit(
                    self.download,
                    item['url'],
                    item.get('filename'),
                    progress_callback,
                    verify_checksum=item.get('checksum')
                )
                futures[future] = item.get('filename', item['url'])
            
            for future in as_completed(futures):
                filename = futures[future]
                try:
                    results[filename] = future.result()
                except Exception as e:
                    print(f"Error downloading {filename}: {e}")
                    results[filename] = False
        
        return results
    
    def get_download_speed(self, url: str, sample_size: int = 1024 * 1024) -> float:
        """
        Get download speed for a URL
        
        Args:
            url: URL to test
            sample_size: Sample size in bytes
        
        Returns:
            Speed in Mbps
        """
        try:
            start_time = time.time()
            response = requests.get(url, stream=True, timeout=10)
            
            downloaded = 0
            for chunk in response.iter_content(chunk_size=8192):
                downloaded += len(chunk)
                if downloaded >= sample_size:
                    break
            
            elapsed = time.time() - start_time
            return (downloaded * 8) / (elapsed * 1000000)
        
        except Exception:
            return 0.0


if __name__ == "__main__":
    downloader = Downloader()
    
    def progress_handler(progress: DownloadProgress):
        print(f"\rDownloading: {progress.percent:.1f}% | "
              f"Speed: {progress.speed_mbps:.2f} Mbps | "
              f"ETA: {progress.eta_seconds}s", end='', flush=True)
    
    # Example download
    # success = downloader.download(
    #     "https://example.com/file.zip",
    #     progress_callback=progress_handler
    # )
