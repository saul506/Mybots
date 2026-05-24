import asyncio
import os

import steppi_bot
import yupfast_bot


async def main():
    await asyncio.gather(
        steppi_bot.client.start(steppi_bot.TOKEN),
        yupfast_bot.bot.start(yupfast_bot.TOKEN),
    )


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Bots detenidos.")
