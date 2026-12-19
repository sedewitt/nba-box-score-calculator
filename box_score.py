team = [
    {'name':'curry', 'fgm':8.7, 'fga':18.6, '3pm':4.4, '3pa':11.3, 'ftm':4.7, 'fta':5.1},
    {'name':'flagg', 'fgm':8.0, 'fga':17.1, '3pm':1.0, '3pa':3.5, 'ftm':4.0, 'fta':4.9},
    {'name':'lebron', 'fgm':8.0, 'fga':15.7, '3pm':1.3, '3pa':4.2, 'ftm':4.0, 'fta':5.4},
    {'name':'maxey', 'fgm':9.9, 'fga':21.4, '3pm':3.1, '3pa':8.6, 'ftm':5.3, 'fta':6.0},
    {'name':'doncic', 'fgm':10.8, 'fga':22.8, '3pm':4.0, '3pa':10.8, 'ftm':7.9, 'fta':10.1},
    {'name':'adams', 'fgm':2.2, 'fga':4.3, '3pm':0, '3pa':0, 'ftm':1.5, 'fta':2.5},
]    
    
def three_pct(player):
    if player['3pa'] == 0:
        return 0.0
    return (player['3pm']/player['3pa']) *100

def fieldgoal_pct(player):
    if player['fga'] ==0:
        return 0.0
    return (player['fgm']/player['fga']) *100

def freethrow_pct(player):
    if player['fta'] ==0:
        return 0.0
    return (player['ftm']/player['fta']) *100

def points(player):
    return 2 * player['fgm'] + player['3pm'] + player['ftm']

def effective_fg(player):
    if player['fga'] ==0:
        return 0.0
    return (player['fgm'] + 0.5 * player['3pm'])/player['fga'] * 100

def trueshooting_pct(player):
    denominator = 2 *(player['fga'] +.44 *player['fta'])
    if denominator ==0:
        return 0.0
    return (points(player) / denominator) *100

name = input('name')
fgm = float(input('fieldgoals made'))
fga = float(input('fieldgoals attempted'))
threem = float(input('3point made'))
threea = float(input('3point attempted'))
ftm = float(input('free throw made'))
fta = float(input('free throw attempted'))

new_player = {'name': name,'fgm':fgm,'fga':fga,'3pm':threem,'3pa':threea,'ftm':ftm,'fta':fta}
team.append(new_player)



for player in team:
    pts = round(points(player),1)
    fg = round(fieldgoal_pct(player),1)
    three = round(three_pct(player),1)
    efg = round(effective_fg(player),1)
    ts = round(trueshooting_pct(player),1)
    print(f'{player['name']}: {pts} pts | fg {player['fgm']}/{player['fga']} ({fg}%) | 3p {player['3pm']}/ {player['3pa']} ({three}%) | efg ({efg}%) | ts ({ts}%)')
   


best_ts = 0
best_name = ''

for player in team:
    ts = round(trueshooting_pct(player),1)
    if ts > best_ts:
        best_ts = ts
        best_name = player['name']
        
print(f'Best shooter: {best_name} ({best_ts}% TS)')


 
#project done