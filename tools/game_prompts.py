MAKE = """Make me a playable 3D game in a blocky, Roblox-style look. It's for my shop: [KEDAI KOPI BORAK]. The prize is [FREE KOPI]. (The square brackets are only there to mark my words. Don't show them in the game.)

The game:
- A colourful Malaysian street of shophouses with bright signs, awnings, trees and a blue sky.
- I start on foot, next to a red kapcai motorbike. When I touch it, I ride it.
- 25 gold coins on the road. I need 10.
- Obstacles: rolling durians that come at me, roadblocks, cones, potholes, and cars (some parked, some moving). A normal jump clears everything except the cars.
- A crash costs me 1 coin, never below 0, and that coin goes back on the road so I can always still win. After a crash I can't be hit again for 1.5 seconds.
- 2 ramps for big jumps, with a clear landing and no cars near them.
- My shop is one of the shophouses, with my name on a big sign and an open front. When I reach 10 coins, a light shows me the way, and the shop stays open even if I crash later. If I arrive with fewer than 10, tell me how many more I need. I ride in, and confetti and a "You won" card appear with the prize and my shop name.
- A start screen where anyone can type their own shop name before they play.

How it should work:
- One HTML file that runs in a web browser. Load three.js from a CDN link, so it needs internet. Everything else is drawn in code: no pictures to download.
- Phone first: a joystick on the left, a big jump button on the right. On a computer: arrow keys and space.
- The camera follows behind me. It never goes inside a wall, and signs, awnings and trees never hide me, even when I ride into the shop.
- Bright and smooth. Use instanced boxes so it runs well on a normal phone.
- Make up your own characters. No Roblox logos, characters or music.

Before you say it's done, test it yourself if you can run code: ride into every kind of obstacle, jump over every kind, then play from start to win. Take a picture at phone size at the start, on the road, at the shop door and on the win card, and check you can always see my character. Fix what fails, and tell me what you couldn't test."""
CHANGE = """This is a finished game in one HTML file. Keep how it plays. Change it for my shop:

- Shop name: [your shop]
- Prize: [your prize]
- What rolls down the road instead of durians: [giant doughnuts]
- The street should look like: [my town, at night, with lanterns]

Show me the new file. Then tell me how to test it on my phone."""
MORE = """Add one thing at a time to my game, and test it before you add the next:

1. A 60 second timer, and my best time on the win card.
2. A shop assistant who waves when I ride in.
3. A second street that is harder than the first."""
