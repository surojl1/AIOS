"""
Main entry point for AIOS
"""
import asyncio
from aios.interface.cli import main

if __name__ == "__main__":
    asyncio.run(main())
