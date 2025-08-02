import unittest
import typing as t

import bs4

import scrape_wiki

# import scrape_wiki

first = """
<table class="wikitable plainrowheaders sticky-header collapsible" style="width: 100%;">
<tbody><tr>
<th scope="col"><br />Flight No.
</th>
<th scope="col">Date and<br />time (<a href="/wiki/Coordinated_Universal_Time" title="Coordinated Universal Time">UTC</a>)
</th>
<th scope="col"><a href="/wiki/List_of_Falcon_9_first-stage_boosters" title="List of Falcon 9 first-stage boosters">Version,<br />booster</a><sup id="cite_ref-booster_5-0" class="reference"><a href="#cite_note-booster-5"><span class="cite-bracket">&#91;</span>a<span class="cite-bracket">&#93;</span></a></sup><br /><sup id="cite_ref-MuskMay2012_6-0" class="reference"><a href="#cite_note-MuskMay2012-6"><span class="cite-bracket">&#91;</span>2<span class="cite-bracket">&#93;</span></a></sup><sup id="cite_ref-block_numbers_7-0" class="reference"><a href="#cite_note-block_numbers-7"><span class="cite-bracket">&#91;</span>3<span class="cite-bracket">&#93;</span></a></sup>
</th>
<th scope="col">Launch<br />site
</th>
<th scope="col">Payload
</th>
<th scope="col">Payload mass
</th>
<th scope="col">Orbit
</th>
<th scope="col">Customer
</th>
<th scope="col">Launch<br />outcome
</th>
<th scope="col"><a href="/wiki/Falcon_9_first-stage_landing_tests" title="Falcon 9 first-stage landing tests">Booster<br />landing</a>
</th></tr>
<tr id="F9-001">
<th scope="row" rowspan="2" style="text-align:center;">1
</th>
<td>4 June 2010<br />18:45
</td>
<td style="background:#D1F2EB"><a href="/wiki/Falcon_9_v1.0" title="Falcon 9 v1.0">F9<span class="nowrap">&#160;</span>v1.0</a><br /><a href="/wiki/List_of_Falcon_9_first-stage_boosters#B0003" title="List of Falcon 9 first-stage boosters">B0003</a>
</td>
<td><a href="/wiki/Cape_Canaveral_Space_Force_Station" title="Cape Canaveral Space Force Station">Cape Canaveral</a>, <a href="/wiki/Cape_Canaveral_Space_Launch_Complex_40" title="Cape Canaveral Space Launch Complex 40">SLC&#x2011;40</a>
</td>
<td><a href="/wiki/Dragon_Spacecraft_Qualification_Unit" title="Dragon Spacecraft Qualification Unit">Dragon Spacecraft Qualification Unit</a>
</td>
<td data-sort-value="" style="background: var(--background-color-interactive, #ececec); color: var(--color-base, inherit); vertical-align: middle; text-align: center;" class="table-na">Unknown
</td>
<td><a href="/wiki/Low_Earth_orbit" title="Low Earth orbit">LEO</a>
</td>
<td><a href="/wiki/SpaceX" title="SpaceX">SpaceX</a>
</td>
<td style="background: #9EFF9E; color:black; vertical-align: middle; text-align: center;" class="table-success">Success
</td>
<td style="background: #FFC7C7; color:black; vertical-align: middle; text-align: center;" class="table-failure">Failure (parachute)
</td></tr>
<tr>
<td colspan="9">First flight of Falcon 9 v1.0.<sup id="cite_ref-sfn20100604_8-0" class="reference"><a href="#cite_note-sfn20100604-8"><span class="cite-bracket">&#91;</span>4<span class="cite-bracket">&#93;</span></a></sup><sup id="cite_ref-MuskMay2012_6-1" class="reference"><a href="#cite_note-MuskMay2012-6"><span class="cite-bracket">&#91;</span>2<span class="cite-bracket">&#93;</span></a></sup><sup id="cite_ref-block_numbers_7-1" class="reference"><a href="#cite_note-block_numbers-7"><span class="cite-bracket">&#91;</span>3<span class="cite-bracket">&#93;</span></a></sup> Used a boilerplate version of Dragon capsule which was not designed to separate from the second stage.<small>(<a href="#First_flight_of_Falcon_9">more details</a>)</small> Attempted to recover the first stage by parachuting it into the ocean, but it burned up on reentry, before the parachutes could deploy.<sup id="cite_ref-parachute_9-0" class="reference"><a href="#cite_note-parachute-9"><span class="cite-bracket">&#91;</span>5<span class="cite-bracket">&#93;</span></a></sup><sup id="cite_ref-ns20110930_10-0" class="reference"><a href="#cite_note-ns20110930-10"><span class="cite-bracket">&#91;</span>6<span class="cite-bracket">&#93;</span></a></sup><sup id="cite_ref-11" class="reference"><a href="#cite_note-11"><span class="cite-bracket">&#91;</span>7<span class="cite-bracket">&#93;</span></a></sup>
</td></tr>
<tr id="F9-002">
<th scope="row" rowspan="2" style="text-align:center;">2
</th>
<td>8 December 2010<br />15:43<sup id="cite_ref-spaceflightnow_Clark_Launch_Report_12-0" class="reference"><a href="#cite_note-spaceflightnow_Clark_Launch_Report-12"><span class="cite-bracket">&#91;</span>8<span class="cite-bracket">&#93;</span></a></sup>
</td>
<td style="background:#D1F2EB"><a href="/wiki/Falcon_9_v1.0" title="Falcon 9 v1.0">F9<span class="nowrap">&#160;</span>v1.0</a><br /><a href="/wiki/List_of_Falcon_9_first-stage_boosters#B0004" title="List of Falcon 9 first-stage boosters">B0004</a>
</td>
<td><a href="/wiki/Cape_Canaveral_Space_Force_Station" title="Cape Canaveral Space Force Station">Cape Canaveral</a>, <a href="/wiki/Cape_Canaveral_Space_Launch_Complex_40" title="Cape Canaveral Space Launch Complex 40">SLC&#x2011;40</a>
</td>
<td><a href="/wiki/SpaceX_COTS_Demo_Flight_1" title="SpaceX COTS Demo Flight 1">SpaceX COTS Demo Flight 1</a> (Dragon C101)
</td>
<td data-sort-value="" style="background: var(--background-color-interactive, #ececec); color: var(--color-base, inherit); vertical-align: middle; text-align: center;" class="table-na">Unknown
</td>
<td><a href="/wiki/Low_Earth_orbit" title="Low Earth orbit">LEO</a>
</td>
<td><a href="/wiki/NASA" title="NASA">NASA</a> (<a href="/wiki/Commercial_Orbital_Transportation_Services" title="Commercial Orbital Transportation Services">COTS</a>)
</td>
<td style="background: #9EFF9E; color:black; vertical-align: middle; text-align: center;" class="table-success">Success
</td>
<td style="background: #FFC7C7; color:black; vertical-align: middle; text-align: center;" class="table-failure">Failure (parachute)
</td></tr>
<tr>
<td colspan="9">Maiden flight of SpaceX's <a href="/wiki/Dragon_capsule" class="mw-redirect" title="Dragon capsule">Dragon capsule</a>, consisting of over 3 hours of testing thruster maneuvering and then reentry.<sup id="cite_ref-spaceflightnow_Clark_unleashing_Dragon_13-0" class="reference"><a href="#cite_note-spaceflightnow_Clark_unleashing_Dragon-13"><span class="cite-bracket">&#91;</span>9<span class="cite-bracket">&#93;</span></a></sup> Second flight of Falcon 9 v1.0.<sup id="cite_ref-MuskMay2012_6-2" class="reference"><a href="#cite_note-MuskMay2012-6"><span class="cite-bracket">&#91;</span>2<span class="cite-bracket">&#93;</span></a></sup><sup id="cite_ref-block_numbers_7-2" class="reference"><a href="#cite_note-block_numbers-7"><span class="cite-bracket">&#91;</span>3<span class="cite-bracket">&#93;</span></a></sup> Attempted to recover the first stage by parachuting it into the ocean, but it disintegrated upon reentry, again before the parachutes were deployed.<sup id="cite_ref-ns20110930_10-1" class="reference"><a href="#cite_note-ns20110930-10"><span class="cite-bracket">&#91;</span>6<span class="cite-bracket">&#93;</span></a></sup><sup id="cite_ref-14" class="reference"><a href="#cite_note-14"><span class="cite-bracket">&#91;</span>10<span class="cite-bracket">&#93;</span></a></sup><small>(<a href="#COTS_demonstration_flights">more details</a>)</small> It also included eight <a href="/wiki/CubeSat" title="CubeSat">CubeSats</a>,<sup id="cite_ref-gunter-dragonc1_15-0" class="reference"><a href="#cite_note-gunter-dragonc1-15"><span class="cite-bracket">&#91;</span>11<span class="cite-bracket">&#93;</span></a></sup> and a wheel of <a href="/wiki/Brou%C3%A8re" title="Brouère">Brouère</a> cheese. Before the launch, SpaceX discovered that there was a crack in the nozzle of the 2nd stage's Merlin vacuum engine. SpaceX cut off the end of the nozzle and got NASA's approval to fly in this configuration.<sup id="cite_ref-Forget_Dragon,_the_Falcon_9_rocket_is_the_secret_sauce_of_SpaceX’s_success_16-0" class="reference"><a href="#cite_note-Forget_Dragon,_the_Falcon_9_rocket_is_the_secret_sauce_of_SpaceX’s_success-16"><span class="cite-bracket">&#91;</span>12<span class="cite-bracket">&#93;</span></a></sup>
</td></tr>
<tr id="F9-003">
<th scope="row" rowspan="2" style="text-align:center;">3
</th>
<td>22 May 2012<br />07:44<sup id="cite_ref-BBC_new_era_17-0" class="reference"><a href="#cite_note-BBC_new_era-17"><span class="cite-bracket">&#91;</span>13<span class="cite-bracket">&#93;</span></a></sup>
</td>
<td style="background:#D1F2EB"><a href="/wiki/Falcon_9_v1.0" title="Falcon 9 v1.0">F9 v1.0</a><br /><a href="/wiki/List_of_Falcon_9_first-stage_boosters#B0005" title="List of Falcon 9 first-stage boosters">B0005</a>
</td>
<td><a href="/wiki/Cape_Canaveral_Space_Force_Station" title="Cape Canaveral Space Force Station">Cape Canaveral</a>, <a href="/wiki/Cape_Canaveral_Space_Launch_Complex_40" title="Cape Canaveral Space Launch Complex 40">SLC&#x2011;40</a>
</td>
<td><a href="/wiki/SpaceX_COTS_Demo_Flight_2" title="SpaceX COTS Demo Flight 2">SpaceX COTS Demo Flight 2</a><sup id="cite_ref-C2_18-0" class="reference"><a href="#cite_note-C2-18"><span class="cite-bracket">&#91;</span>14<span class="cite-bracket">&#93;</span></a></sup><br />(Dragon C102)
</td>
<td>525&#160;kg (1,157&#160;lb)<sup id="cite_ref-19" class="reference"><a href="#cite_note-19"><span class="cite-bracket">&#91;</span>15<span class="cite-bracket">&#93;</span></a></sup> (excl. Dragon mass)
</td>
<td><a href="/wiki/Low_Earth_orbit" title="Low Earth orbit">LEO</a> (<a href="/wiki/International_Space_Station" title="International Space Station">ISS</a>)
</td>
<td><a href="/wiki/NASA" title="NASA">NASA</a> (<a href="/wiki/Commercial_Orbital_Transportation_Services" title="Commercial Orbital Transportation Services">COTS</a>)
</td>
<td style="background: #9EFF9E; color:black; vertical-align: middle; text-align: center;" class="table-success">Success<sup id="cite_ref-20" class="reference"><a href="#cite_note-20"><span class="cite-bracket">&#91;</span>16<span class="cite-bracket">&#93;</span></a></sup>
</td>
<td style="background: #EEE; color:black; vertical-align: middle; white-space: nowrap; text-align: center;" class="table-noAttempt">No attempt
</td></tr>
<tr>
<td colspan="9">The Dragon spacecraft demonstrated a series of tests before it was allowed to approach the <a href="/wiki/International_Space_Station" title="International Space Station">International Space Station</a>. Two days later, it became the first commercial spacecraft to board the ISS.<sup id="cite_ref-BBC_new_era_17-1" class="reference"><a href="#cite_note-BBC_new_era-17"><span class="cite-bracket">&#91;</span>13<span class="cite-bracket">&#93;</span></a></sup> <small>(<a href="#COTS_demonstration_flights">more details</a>)</small>
</td></tr>
<tr id="F9-004">
<th scope="row" rowspan="3" style="text-align:center;">4
</th>
<td rowspan="2">8 October 2012<br />00:35<sup id="cite_ref-SFN_LLog_21-0" class="reference"><a href="#cite_note-SFN_LLog-21"><span class="cite-bracket">&#91;</span>17<span class="cite-bracket">&#93;</span></a></sup>
</td>
<td style="background:#D1F2EB" rowspan="2"><a href="/wiki/Falcon_9_v1.0" title="Falcon 9 v1.0">F9 v1.0</a><br /><a href="/wiki/List_of_Falcon_9_first-stage_boosters#B0006" title="List of Falcon 9 first-stage boosters">B0006</a>
</td>
<td rowspan="2"><a href="/wiki/Cape_Canaveral_Space_Force_Station" title="Cape Canaveral Space Force Station">Cape Canaveral</a>, <a href="/wiki/Cape_Canaveral_Space_Launch_Complex_40" title="Cape Canaveral Space Launch Complex 40">SLC&#x2011;40</a>
</td>
<td><a href="/wiki/SpaceX_CRS-1" title="SpaceX CRS-1">SpaceX CRS-1</a><sup id="cite_ref-sxManifest20120925_22-0" class="reference"><a href="#cite_note-sxManifest20120925-22"><span class="cite-bracket">&#91;</span>18<span class="cite-bracket">&#93;</span></a></sup><br />(Dragon C103)
</td>
<td>4,700&#160;kg (10,400&#160;lb) (excl. Dragon mass)
</td>
<td><a href="/wiki/Low_Earth_orbit" title="Low Earth orbit">LEO</a> (<a href="/wiki/International_Space_Station" title="International Space Station">ISS</a>)
</td>
<td><a href="/wiki/NASA" title="NASA">NASA</a> (<a href="/wiki/Commercial_Resupply_Services" title="Commercial Resupply Services">CRS</a>)
</td>
<td style="background: #9EFF9E; color:black; vertical-align: middle; text-align: center;" class="table-success">Success
</td>
<td style="background:#ececec; text-align:center;" rowspan="2"><span class="nowrap">No attempt</span>
</td></tr>
<tr>
<td><a href="/wiki/Orbcomm_(satellite)" title="Orbcomm (satellite)">Orbcomm-OG2</a><sup id="cite_ref-Orbcomm_23-0" class="reference"><a href="#cite_note-Orbcomm-23"><span class="cite-bracket">&#91;</span>19<span class="cite-bracket">&#93;</span></a></sup>
</td>
<td>172&#160;kg (379&#160;lb)<sup id="cite_ref-gunter-og2_24-0" class="reference"><a href="#cite_note-gunter-og2-24"><span class="cite-bracket">&#91;</span>20<span class="cite-bracket">&#93;</span></a></sup>
</td>
<td><a href="/wiki/Low_Earth_orbit" title="Low Earth orbit">LEO</a>
</td>
<td><a href="/wiki/Orbcomm" title="Orbcomm">Orbcomm</a>
</td>
<td style="background: #FFB; color:black; vertical-align: middle; text-align: center;" class="table-partial">Partial failure<sup id="cite_ref-nyt-20121030_25-0" class="reference"><a href="#cite_note-nyt-20121030-25"><span class="cite-bracket">&#91;</span>21<span class="cite-bracket">&#93;</span></a></sup>
</td></tr>
<tr>
<td colspan="9">CRS-1 was successful, but the <a href="/wiki/Secondary_payload" title="Secondary payload">secondary payload</a> was inserted into an abnormally low orbit and subsequently lost. This was due to one of the nine <a href="/wiki/SpaceX_Merlin" title="SpaceX Merlin">Merlin engines</a> shutting down during the launch, and NASA declining a second reignition, as per <a href="/wiki/International_Space_Station" title="International Space Station">ISS</a> visiting vehicle safety rules, the primary payload owner is contractually allowed to decline a second reignition. NASA stated that this was because SpaceX could not guarantee a high enough likelihood of the second stage completing the second burn successfully which was required to avoid any risk of secondary payload's collision with the ISS.<sup id="cite_ref-OrbcommTotalLoss_26-0" class="reference"><a href="#cite_note-OrbcommTotalLoss-26"><span class="cite-bracket">&#91;</span>22<span class="cite-bracket">&#93;</span></a></sup><sup id="cite_ref-sn20121011_27-0" class="reference"><a href="#cite_note-sn20121011-27"><span class="cite-bracket">&#91;</span>23<span class="cite-bracket">&#93;</span></a></sup><sup id="cite_ref-28" class="reference"><a href="#cite_note-28"><span class="cite-bracket">&#91;</span>24<span class="cite-bracket">&#93;</span></a></sup>
</td></tr>
<tr id="F9-005">
<th scope="row" rowspan="2" style="text-align:center;">5
</th>
<td>1 March 2013<br />15:10
</td>
<td style="background:#D1F2EB"><a href="/wiki/Falcon_9_v1.0" title="Falcon 9 v1.0">F9 v1.0</a><br /><a href="/wiki/List_of_Falcon_9_first-stage_boosters#B0007" title="List of Falcon 9 first-stage boosters">B0007</a>
</td>
<td><a href="/wiki/Cape_Canaveral_Space_Force_Station" title="Cape Canaveral Space Force Station">Cape Canaveral</a>, <a href="/wiki/Cape_Canaveral_Space_Launch_Complex_40" title="Cape Canaveral Space Launch Complex 40">SLC&#x2011;40</a>
</td>
<td><a href="/wiki/SpaceX_CRS-2" title="SpaceX CRS-2">SpaceX CRS-2</a><sup id="cite_ref-sxManifest20120925_22-1" class="reference"><a href="#cite_note-sxManifest20120925-22"><span class="cite-bracket">&#91;</span>18<span class="cite-bracket">&#93;</span></a></sup><br />(Dragon C104)
</td>
<td>4,877&#160;kg (10,752&#160;lb) (excl. Dragon mass)
</td>
<td><a href="/wiki/Low_Earth_orbit" title="Low Earth orbit">LEO</a> (<a href="/wiki/ISS" class="mw-redirect" title="ISS">ISS</a>)
</td>
<td><a href="/wiki/NASA" title="NASA">NASA</a> (<a href="/wiki/Commercial_Resupply_Services" title="Commercial Resupply Services">CRS</a>)
</td>
<td style="background: #9EFF9E; color:black; vertical-align: middle; text-align: center;" class="table-success">Success
</td>
<td style="background: #EEE; color:black; vertical-align: middle; white-space: nowrap; text-align: center;" class="table-noAttempt">No attempt
</td></tr>
<tr>
<td colspan="9">Last launch of the original Falcon 9 v1.0 <a href="/wiki/Launch_vehicle" title="Launch vehicle">launch vehicle</a>, first use of the unpressurized trunk section of Dragon.<sup id="cite_ref-sxf9_20110321_29-0" class="reference"><a href="#cite_note-sxf9_20110321-29"><span class="cite-bracket">&#91;</span>25<span class="cite-bracket">&#93;</span></a></sup>
</td></tr>
<tr id="F9-006">
<th scope="row" rowspan="2" style="text-align:center;">6
</th>
<td>29 September 2013<br />16:00<sup id="cite_ref-pa20130930_30-0" class="reference"><a href="#cite_note-pa20130930-30"><span class="cite-bracket">&#91;</span>26<span class="cite-bracket">&#93;</span></a></sup>
</td>
<td style="background:#D1F2EB"><a href="/wiki/Falcon_9_v1.1" title="Falcon 9 v1.1">F9 v1.1</a><br /><a href="/wiki/List_of_Falcon_9_first-stage_boosters#B1003" title="List of Falcon 9 first-stage boosters">B1003</a>
</td>
<td><a href="/wiki/Vandenberg_Space_Force_Base" title="Vandenberg Space Force Base">Vandenberg</a>, <a href="/wiki/Vandenberg_Space_Launch_Complex_4" title="Vandenberg Space Launch Complex 4">SLC&#x2011;4E</a>
</td>
<td><a href="/wiki/CASSIOPE" title="CASSIOPE">CASSIOPE</a><sup id="cite_ref-sxManifest20120925_22-2" class="reference"><a href="#cite_note-sxManifest20120925-22"><span class="cite-bracket">&#91;</span>18<span class="cite-bracket">&#93;</span></a></sup><sup id="cite_ref-CASSIOPE_MDA_31-0" class="reference"><a href="#cite_note-CASSIOPE_MDA-31"><span class="cite-bracket">&#91;</span>27<span class="cite-bracket">&#93;</span></a></sup>
</td>
<td>500&#160;kg (1,100&#160;lb)
</td>
<td><a href="/wiki/Polar_orbit" title="Polar orbit">Polar orbit</a> <a href="/wiki/Low_Earth_orbit" title="Low Earth orbit">LEO</a>
</td>
<td><a href="/wiki/Maxar_Technologies" title="Maxar Technologies">MDA</a>
</td>
<td style="background: #9EFF9E; color:black; vertical-align: middle; text-align: center;" class="table-success">Success<sup id="cite_ref-pa20130930_30-1" class="reference"><a href="#cite_note-pa20130930-30"><span class="cite-bracket">&#91;</span>26<span class="cite-bracket">&#93;</span></a></sup>
</td>
<td style="background: #FFC7C7; color:black; vertical-align: middle; text-align: center;" class="table-failure">Failure (ocean)<sup id="cite_ref-ocean_landing_32-0" class="reference"><a href="#cite_note-ocean_landing-32"><span class="cite-bracket">&#91;</span>b<span class="cite-bracket">&#93;</span></a></sup>
</td></tr>
<tr>
<td colspan="9">First commercial mission with a private customer, first launch from Vandenberg, and demonstration flight of Falcon 9 v1.1 with an improved 13-tonne to LEO capacity.<sup id="cite_ref-sxf9_20110321_29-1" class="reference"><a href="#cite_note-sxf9_20110321-29"><span class="cite-bracket">&#91;</span>25<span class="cite-bracket">&#93;</span></a></sup> After separation from the second stage carrying Canadian commercial and scientific satellites, the first stage booster performed a controlled reentry,<sup id="cite_ref-33" class="reference"><a href="#cite_note-33"><span class="cite-bracket">&#91;</span>28<span class="cite-bracket">&#93;</span></a></sup> and an <a href="/wiki/Falcon_9_first-stage_landing_tests" title="Falcon 9 first-stage landing tests">ocean touchdown test</a> for the first time. This provided good test data, even though the booster started rolling as it neared the ocean, leading to the shutdown of the central engine as the roll depleted it of fuel, resulting in a hard impact with the ocean.<sup id="cite_ref-pa20130930_30-2" class="reference"><a href="#cite_note-pa20130930-30"><span class="cite-bracket">&#91;</span>26<span class="cite-bracket">&#93;</span></a></sup> This was the first known attempt of a rocket engine being lit to perform a supersonic retro propulsion, and allowed SpaceX to enter a public-private partnership with <a href="/wiki/NASA" title="NASA">NASA</a> and its Mars entry, descent, and landing technologies research projects.<sup id="cite_ref-34" class="reference"><a href="#cite_note-34"><span class="cite-bracket">&#91;</span>29<span class="cite-bracket">&#93;</span></a></sup> <small>(<a href="#Maiden_flight_of_v1.1">more details</a>)</small> This was also the first orbital launch using SpaceX's upgraded <a href="/wiki/Merlin_1D" class="mw-redirect" title="Merlin 1D">Merlin 1D</a> rocket engine.<sup id="cite_ref-nsfdc20130929_35-0" class="reference"><a href="#cite_note-nsfdc20130929-35"><span class="cite-bracket">&#91;</span>30<span class="cite-bracket">&#93;</span></a></sup>
</td></tr>
<tr id="F9-007">
<th scope="row" rowspan="2" style="text-align:center;">7
</th>
<td>3 December 2013<br />22:41<sup id="cite_ref-sfn_wwls20130624_36-0" class="reference"><a href="#cite_note-sfn_wwls20130624-36"><span class="cite-bracket">&#91;</span>31<span class="cite-bracket">&#93;</span></a></sup>
</td>
<td style="background:#D1F2EB"><a href="/wiki/Falcon_9_v1.1" title="Falcon 9 v1.1">F9 v1.1</a><br /><a href="/wiki/List_of_Falcon_9_first-stage_boosters#B1004" title="List of Falcon 9 first-stage boosters">B1004</a>
</td>
<td><a href="/wiki/Cape_Canaveral_Space_Force_Station" title="Cape Canaveral Space Force Station">Cape Canaveral</a>, <a href="/wiki/Cape_Canaveral_Space_Launch_Complex_40" title="Cape Canaveral Space Launch Complex 40">SLC&#x2011;40</a>
</td>
<td><a href="/wiki/SES-8" title="SES-8">SES-8</a><sup id="cite_ref-sxManifest20120925_22-3" class="reference"><a href="#cite_note-sxManifest20120925-22"><span class="cite-bracket">&#91;</span>18<span class="cite-bracket">&#93;</span></a></sup><sup id="cite_ref-spx-pr_37-0" class="reference"><a href="#cite_note-spx-pr-37"><span class="cite-bracket">&#91;</span>32<span class="cite-bracket">&#93;</span></a></sup><sup id="cite_ref-aw20110323_38-0" class="reference"><a href="#cite_note-aw20110323-38"><span class="cite-bracket">&#91;</span>33<span class="cite-bracket">&#93;</span></a></sup>
</td>
<td>3,170&#160;kg (6,990&#160;lb)
</td>
<td><a href="/wiki/Geostationary_transfer_orbit" title="Geostationary transfer orbit">GTO</a>
</td>
<td><a href="/wiki/SES_S.A." class="mw-redirect" title="SES S.A.">SES</a>
</td>
<td style="background: #9EFF9E; color:black; vertical-align: middle; text-align: center;" class="table-success">Success<sup id="cite_ref-SNMissionStatus7_39-0" class="reference"><a href="#cite_note-SNMissionStatus7-39"><span class="cite-bracket">&#91;</span>34<span class="cite-bracket">&#93;</span></a></sup>
</td>
<td style="background: #EEE; color:black; vertical-align: middle; white-space: nowrap; text-align: center;" class="table-noAttempt">No attempt<br /><sup id="cite_ref-sf10120131203_40-0" class="reference"><a href="#cite_note-sf10120131203-40"><span class="cite-bracket">&#91;</span>35<span class="cite-bracket">&#93;</span></a></sup>
</td></tr>
<tr>
<td colspan="9">First <a href="/wiki/Geostationary_transfer_orbit" title="Geostationary transfer orbit">geostationary transfer orbit</a> (GTO) launch for Falcon 9,<sup id="cite_ref-spx-pr_37-1" class="reference"><a href="#cite_note-spx-pr-37"><span class="cite-bracket">&#91;</span>32<span class="cite-bracket">&#93;</span></a></sup> and first successful reignition of the second stage.<sup id="cite_ref-41" class="reference"><a href="#cite_note-41"><span class="cite-bracket">&#91;</span>36<span class="cite-bracket">&#93;</span></a></sup> SES-8 was inserted into a <a href="/wiki/Supersynchronous_orbit" title="Supersynchronous orbit">supersynchronous transfer orbit</a> of 79,341&#160;km (49,300&#160;mi) in apogee with an <a href="/wiki/Orbital_inclination" title="Orbital inclination">inclination</a> of 20.55° to the <a href="/wiki/Equator" title="Equator">equator</a>.
</td></tr></tbody></table>
"""

basic = """
<tr id="F9-001">
<th rowspan="2" scope="row" style="text-align:center;">1
</th>
<td>4 June 2010<br/>18:45
</td>
<td style="background:#D1F2EB"><a href="/wiki/Falcon_9_v1.0" title="Falcon 9 v1.0">F9<span class="nowrap"> </span>v1.0</a><br/><a href="/wiki/List_of_Falcon_9_first-stage_boosters#B0003" title="List of Falcon 9 first-stage boosters">B0003</a>
</td>
<td><a href="/wiki/Cape_Canaveral_Space_Force_Station" title="Cape Canaveral Space Force Station">Cape Canaveral</a>, <a href="/wiki/Cape_Canaveral_Space_Launch_Complex_40" title="Cape Canaveral Space Launch Complex 40">SLC‑40</a>
</td>
<td><a href="/wiki/Dragon_Spacecraft_Qualification_Unit" title="Dragon Spacecraft Qualification Unit">Dragon Spacecraft Qualification Unit</a>
</td>
<td class="table-na" data-sort-value="" style="background: var(--background-color-interactive, #ececec); color: var(--color-base, inherit); vertical-align: middle; text-align: center;">Unknown
</td>
<td><a href="/wiki/Low_Earth_orbit" title="Low Earth orbit">LEO</a>
</td>
<td><a href="/wiki/SpaceX" title="SpaceX">SpaceX</a>
</td>
<td class="table-success" style="background: #9EFF9E; color:black; vertical-align: middle; text-align: center;">Success
</td>
<td class="table-failure" style="background: #FFC7C7; color:black; vertical-align: middle; text-align: center;">Failure (parachute)
</td></tr>
<tr>
<td colspan="9">First flight of Falcon 9 v1.0.<sup class="reference" id="cite_ref-sfn20100604_8-0"><a href="#cite_note-sfn20100604-8"><span class="cite-bracket">[</span>4<span class="cite-bracket">]</span></a></sup><sup class="reference" id="cite_ref-MuskMay2012_6-1"><a href="#cite_note-MuskMay2012-6"><span class="cite-bracket">[</span>2<span class="cite-bracket">]</span></a></sup><sup class="reference" id="cite_ref-block_numbers_7-1"><a href="#cite_note-block_numbers-7"><span class="cite-bracket">[</span>3<span class="cite-bracket">]</span></a></sup> Used a boilerplate version of Dragon capsule which was not designed to separate from the second stage.<small>(<a href="#First_flight_of_Falcon_9">more details</a>)</small> Attempted to recover the first stage by parachuting it into the ocean, but it burned up on reentry, before the parachutes could deploy.<sup class="reference" id="cite_ref-parachute_9-0"><a href="#cite_note-parachute-9"><span class="cite-bracket">[</span>5<span class="cite-bracket">]</span></a></sup><sup class="reference" id="cite_ref-ns20110930_10-0"><a href="#cite_note-ns20110930-10"><span class="cite-bracket">[</span>6<span class="cite-bracket">]</span></a></sup><sup class="reference" id="cite_ref-11"><a href="#cite_note-11"><span class="cite-bracket">[</span>7<span class="cite-bracket">]</span></a></sup>
</td></tr>
"""

multiple_payloads = """
<tr id="F9-004">
<th rowspan="3" scope="row" style="text-align:center;">4
</th>
<td rowspan="2">8 October 2012<br/>00:35<sup class="reference" id="cite_ref-SFN_LLog_21-0"><a href="#cite_note-SFN_LLog-21"><span class="cite-bracket">[</span>17<span class="cite-bracket">]</span></a></sup>
</td>
<td rowspan="2" style="background:#D1F2EB"><a href="/wiki/Falcon_9_v1.0" title="Falcon 9 v1.0">F9 v1.0</a><br/><a href="/wiki/List_of_Falcon_9_first-stage_boosters#B0006" title="List of Falcon 9 first-stage boosters">B0006</a>
</td>
<td rowspan="2"><a href="/wiki/Cape_Canaveral_Space_Force_Station" title="Cape Canaveral Space Force Station">Cape Canaveral</a>, <a href="/wiki/Cape_Canaveral_Space_Launch_Complex_40" title="Cape Canaveral Space Launch Complex 40">SLC‑40</a>
</td>
<td><a href="/wiki/SpaceX_CRS-1" title="SpaceX CRS-1">SpaceX CRS-1</a><sup class="reference" id="cite_ref-sxManifest20120925_22-0"><a href="#cite_note-sxManifest20120925-22"><span class="cite-bracket">[</span>18<span class="cite-bracket">]</span></a></sup><br/>(Dragon C103)
</td>
<td>4,700 kg (10,400 lb) (excl. Dragon mass)
</td>
<td><a href="/wiki/Low_Earth_orbit" title="Low Earth orbit">LEO</a> (<a href="/wiki/International_Space_Station" title="International Space Station">ISS</a>)
</td>
<td><a href="/wiki/NASA" title="NASA">NASA</a> (<a href="/wiki/Commercial_Resupply_Services" title="Commercial Resupply Services">CRS</a>)
</td>
<td class="table-success" style="background: #9EFF9E; color:black; vertical-align: middle; text-align: center;">Success
</td>
<td rowspan="2" style="background:#ececec; text-align:center;"><span class="nowrap">No attempt</span>
</td></tr>
<tr>
<td><a href="/wiki/Orbcomm_(satellite)" title="Orbcomm (satellite)">Orbcomm-OG2</a><sup class="reference" id="cite_ref-Orbcomm_23-0"><a href="#cite_note-Orbcomm-23"><span class="cite-bracket">[</span>19<span class="cite-bracket">]</span></a></sup>
</td>
<td>172 kg (379 lb)<sup class="reference" id="cite_ref-gunter-og2_24-0"><a href="#cite_note-gunter-og2-24"><span class="cite-bracket">[</span>20<span class="cite-bracket">]</span></a></sup>
</td>
<td><a href="/wiki/Low_Earth_orbit" title="Low Earth orbit">LEO</a>
</td>
<td><a href="/wiki/Orbcomm" title="Orbcomm">Orbcomm</a>
</td>
<td class="table-partial" style="background: #FFB; color:black; vertical-align: middle; text-align: center;">Partial failure<sup class="reference" id="cite_ref-nyt-20121030_25-0"><a href="#cite_note-nyt-20121030-25"><span class="cite-bracket">[</span>21<span class="cite-bracket">]</span></a></sup>
</td></tr>
<tr>
<td colspan="9">CRS-1 was successful, but the <a href="/wiki/Secondary_payload" title="Secondary payload">secondary payload</a> was inserted into an abnormally low orbit and subsequently lost. This was due to one of the nine <a href="/wiki/SpaceX_Merlin" title="SpaceX Merlin">Merlin engines</a> shutting down during the launch, and NASA declining a second reignition, as per <a href="/wiki/International_Space_Station" title="International Space Station">ISS</a> visiting vehicle safety rules, the primary payload owner is contractually allowed to decline a second reignition. NASA stated that this was because SpaceX could not guarantee a high enough likelihood of the second stage completing the second burn successfully which was required to avoid any risk of secondary payload's collision with the ISS.<sup class="reference" id="cite_ref-OrbcommTotalLoss_26-0"><a href="#cite_note-OrbcommTotalLoss-26"><span class="cite-bracket">[</span>22<span class="cite-bracket">]</span></a></sup><sup class="reference" id="cite_ref-sn20121011_27-0"><a href="#cite_note-sn20121011-27"><span class="cite-bracket">[</span>23<span class="cite-bracket">]</span></a></sup><sup class="reference" id="cite_ref-28"><a href="#cite_note-28"><span class="cite-bracket">[</span>24<span class="cite-bracket">]</span></a></sup>
</td></tr>
"""

header = """
<tr>
<th scope="col"><br/>Flight No.
</th>
<th scope="col">Date and<br/>time (<a href="/wiki/Coordinated_Universal_Time" title="Coordinated Universal Time">UTC</a>)
</th>
<th scope="col"><a href="/wiki/List_of_Falcon_9_first-stage_boosters" title="List of Falcon 9 first-stage boosters">Version,<br/>booster</a><sup class="reference" id="cite_ref-booster_5-0"><a href="#cite_note-booster-5"><span class="cite-bracket">[</span>a<span class="cite-bracket">]</span></a></sup><br/><sup class="reference" id="cite_ref-MuskMay2012_6-0"><a href="#cite_note-MuskMay2012-6"><span class="cite-bracket">[</span>2<span class="cite-bracket">]</span></a></sup><sup class="reference" id="cite_ref-block_numbers_7-0"><a href="#cite_note-block_numbers-7"><span class="cite-bracket">[</span>3<span class="cite-bracket">]</span></a></sup>
</th>
<th scope="col">Launch<br/>site
</th>
<th scope="col">Payload
</th>
<th scope="col">Payload mass
</th>
<th scope="col">Orbit
</th>
<th scope="col">Customer
</th>
<th scope="col">Launch<br/>outcome
</th>
<th scope="col"><a href="/wiki/Falcon_9_first-stage_landing_tests" title="Falcon 9 first-stage landing tests">Booster<br/>landing</a>
</th></tr>
"""


def soup(s: str) -> bs4.Tag:
    return bs4.BeautifulSoup(s, "html.parser")


class Test(unittest.TestCase):
    # def test_get_page(self):
    #     self.assertEqual(scrape_wiki.get_page(scrape_wiki.pages[0][0]), "")

    def test_parse_page(self):
        self.assertEqual(scrape_wiki.parse_page(first), "")

    def test_process_header(self):
        result = scrape_wiki.process_header(soup(header))
        expected = [
            "Flight No.",
            "Date and time (UTC)",
            "Version, booster",
            "Launch site",
            "Payload",
            "Payload mass",
            "Orbit",
            "Customer",
            "Launch outcome",
            "Booster landing",
        ]

        self.assertEqual(result, expected)

    def test_process_raw_data(self):
        result = scrape_wiki.process_raw_data(soup(basic).find_all("tr")[0])

        expected = [
            "1",
            "4 June 2010 18:45",
            "F9 v1.0 B0003",
            "Cape Canaveral, SLC-40",
            "Dragon Spacecraft Qualification Unit",
            "Unknown",
            "LEO",
            "SpaceX",
            "Success",
            "Failure (parachute)",
        ]

        self.assertEqual(result, expected)

    def test_process_data(self):
        result = scrape_wiki.process_data(soup(basic).find_all("tr")[0])

        expected = [
            "1",
            "4 June 2010 18:45",
            [
                [
                    "F9 v1.0 B0003",
                    "Failure (parachute)",
                ]
            ],
            [
                [
                    "Cape Canaveral, SLC-40",
                    "Dragon Spacecraft Qualification Unit",
                    "Unknown",
                    "LEO",
                    "SpaceX",
                    "Success",
                ]
            ],
        ]

        self.assertEqual(result, expected)

    def test_remove_annotations(self):
        a = "foo"
        b = "foo[1]"
        c = "foo[1][a]"

        expected = "foo"

        self.assertEqual(scrape_wiki.remove_annotations(a), expected)
        self.assertEqual(scrape_wiki.remove_annotations(b), expected)
        self.assertEqual(scrape_wiki.remove_annotations(c), expected)
