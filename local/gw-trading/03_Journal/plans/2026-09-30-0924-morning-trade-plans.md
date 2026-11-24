# GW trade plans, 2026-09-30 09:24 (morning)

```
  ORCL PUTS  |  WEEKLY TURNED (fresh)  |  3D 4/4  W 3/4  8D 0/4  |  last 137.79
    Market for puts: n/a, UNKNOWN (index data missing) |   |  FOCUS LIST #4
    Best price:   bounce into 142.13 to 143.15 (3-Day MA cluster)
    Invalidation: close above 145.07
    Target 1:     118.77  (3-Day BL 118.77)
    Target 2:     110.29  (8-Day BL 110.29)
    Reward/risk:  9.8 to 1 from the zone, 2.6 to 1 at today's price
    Expiration:   2026-11-13
    Size:         HALF: $500 max premium (Daily spent)
    Daily rope:   4.7% to the Daily BL (AlchemCharts band)
    Check:        gw_trade check ORCL puts 2026-11-13 <premium> <contracts>
    Log it:       gw_trade open ORCL puts 2026-11-13 <premium> <contracts> --strike <strike> --invalidation 145.07
    Backtest:     ORCL PUTS 3-Day turns since Sep 2021, today's plan replayed (stop 5.3%, Target 1 13.8%, 10 days)
                  All turns: 27 | target first 4 | stop first 9 | neither 14 | 10d avg +1.3% your way
                  WEEKLY TURNED only: 6 | target 0 | stop 3 | neither 3 | 10d avg +0.2%
    History says: AGAINST: target first only 31% of resolved all 3-Day turns
    What mattered on ORCL (pattern; %K is signed so high = already run your way):
      Daily %K: higher was better. At or below 87.7 -1.0% (target 15%, n 13), above +3.5% (target 15%, n 13). Today 92.4: FAVORABLE side (+3.5% avg)
      Stretch vs Daily MA21 %: higher was better. At or below 4.8 -0.4% (target 15%, n 13), above +2.9% (target 15%, n 13). Today 6.1: FAVORABLE side (+2.9% avg)
      Room to Daily band %: higher was better. At or below 1.2 -0.4% (target 8%, n 13), above +2.9% (target 23%, n 13). Today 5.4: FAVORABLE side (+2.9% avg)

  CRDO CALLS  |  NOTHING TURNED (fresh)  |  3D 4/4  W 1/4  8D 0/4  |  last 192.35
    Market for calls: n/a, UNKNOWN (index data missing) |   |  FOCUS LIST #2
    Best price:   EXTENDED 20% past the 3-Day MA3 (160.73). Wait for a pullback toward it, or skip
    Invalidation: close below 175.95
    Target 1:     216.74 to 218.98  (3-Day MA21 216.74, 3-Day MA34 217.12, Weekly MA21 218.98)
    Target 2:     283.11 to 283.64  (Weekly BU 283.11, 3-Day BU 283.64)
    Reward/risk:  1.5 to 1 from the zone, 1.5 to 1 at today's price
    Expiration:   2026-11-13
    Size:         FULL: $1,000 max premium. Half if the Daily %K pins before entry
    Daily rope:   14.7% to the Daily BU (AlchemCharts band)
    Caution:      Daily %K 80: only 0 points before spent. Wait for the dip, it resets the room
    Caution:      At today's price the reward to risk is 1.5 to 1. Don't chase
    Check:        gw_trade check CRDO calls 2026-11-13 <premium> <contracts>
    Log it:       gw_trade open CRDO calls 2026-11-13 <premium> <contracts> --strike <strike> --invalidation 175.95
    Backtest:     CRDO CALLS 3-Day turns since Jan 2022, today's plan replayed (stop 8.5%, Target 1 12.7%, 10 days)
                  All turns: 27 | target first 9 | stop first 15 | neither 3 | 10d avg +4.0% your way
                  NOTHING TURNED only: 13 | target 6 | stop 5 | neither 2 | 10d avg +13.5%
    History says: MIXED: target first 55% of resolved NOTHING TURNED setups. Today is on the weak side of: Market score (QQQ D+3D)
    What mattered on CRDO (pattern; %K is signed so high = already run your way):
      8-Day %K: lower was better. At or below 50.3 +15.5% (target 50%, n 14), above -8.4% (target 15%, n 13). Today 33.7: FAVORABLE side (+15.5% avg)
      RS 63d vs QQQ: lower was better. At or below 32.4 +13.7% (target 43%, n 14), above -6.5% (target 23%, n 13). Today -27.5: FAVORABLE side (+13.7% avg)
      Market score (QQQ D+3D): higher was better. At or below 7 -3.5% (target 24%, n 17), above +16.7% (target 50%, n 10). Today 6: UNFAVORABLE side (-3.5% avg)

  AMZN PUTS  |  WEEKLY TURNED (fresh)  |  3D 4/4  W 4/4  8D 2/4  |  last 246.67
    Market for puts: n/a, UNKNOWN (index data missing) | 
    Best price:   bounce into 252.33 to 255.07 (3-Day MA cluster)
    Invalidation: close above 256.38
    Target 1:     242.38 to 242.91  (3-Day MA55 242.91, 8-Day MA21 242.51, Weekly MA34 242.38)
    Target 2:     237.17 to 238.23  (3-Day MA89 238.23, Weekly MA55 237.78, 8-Day MA34 237.17)
    Reward/risk:  4.0 to 1 from the zone, 0.4 to 1 at today's price
    Expiration:   2026-10-23 (last Friday before earnings Oct 29)
    Size:         FULL: $1,000 max premium. Half if the Daily %K pins before entry
    Daily rope:   1.0% to the Daily BL (AlchemCharts band)
    Caution:      Weekly StochRSI %K 22.8: the weekly leg is mature. Take Target 1
    Caution:      Daily %K 21: only 1 points before spent. Wait for the bounce, it resets the room
    Caution:      Daily rope 1.0%: price is near the Daily BL. Moves stall at the band; expect a bounce first
    Caution:      8-Day about to flip your way (CC 255.42 vs 255.36, DMI 17.4/17.2). When it does the setup becomes ALIGNED, the late stage. Entry window is before the next 8-Day close
    Caution:      At today's price the reward to risk is 0.4 to 1. Don't chase
    Check:        gw_trade check AMZN puts 2026-10-23 <premium> <contracts>
    Log it:       gw_trade open AMZN puts 2026-10-23 <premium> <contracts> --strike <strike> --invalidation 256.38
    Backtest:     AMZN PUTS 3-Day turns since Sep 2021, today's plan replayed (stop 3.9%, Target 1 1.5%, 10 days)
                  All turns: 29 | target first 18 | stop first 11 | neither 0 | 10d avg -2.1% your way
                  WEEKLY TURNED only: 11 | target 8 | stop 3 | neither 0 | 10d avg +0.3%
    History says: SUPPORTS: target first 73% of resolved WEEKLY TURNED setups. Today is on the weak side of: 8-Day score, Daily %K, 3-Day %K
    What mattered on AMZN (pattern; %K is signed so high = already run your way):
      8-Day score: lower was better. At or below 1 +1.0% (target 78%, n 18), above -7.6% (target 30%, n 10). Today 2: UNFAVORABLE side (-7.6% avg)
      Daily %K: higher was better. At or below 85.8 -4.5% (target 50%, n 14), above +0.4% (target 71%, n 14). Today 78.7: UNFAVORABLE side (-4.5% avg)
      3-Day %K: lower was better. At or below 67.1 +0.3% (target 71%, n 14), above -4.5% (target 50%, n 14). Today 67.4: UNFAVORABLE side (-4.5% avg)

```
