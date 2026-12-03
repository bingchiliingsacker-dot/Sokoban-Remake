from . import level_gen
from enum import Enum
import copy

# Players action
class Direction(Enum):
    UP = (-1, 0)
    DOWN = (1, 0)
    LEFT = (0, -1)
    RIGHT = (0, 1)
    UNDO = None

def _entity_on_red(
    level_id: int,
    entity_cords: tuple[int, int]
) -> bool:
    return entity_cords in level_gen.LEVELS_REDS[level_id]

# Updates the box movement
def _upd_box(
    level_id: int,
    action: Direction,
    player_idx: int,
    i: int
) -> tuple[bool, bool] | None:
    on_red = _entity_on_red(level_id, (i, player_idx))
    
    if action is not None:
    	x, y = action.value
    else:
    	# Just returns if the button clicked is undo
    	return None
    
    destination = (
    	i + 2 * x,
    	player_idx + 2 * y
    )
    
    if level_gen.LEVELS_COP[level_id][destination[0]][destination[1]] not in (
        level_gen.WALL,
        level_gen.BOX,
        level_gen.SUCCESSFUL_BOX
    ):
        	level_gen.LEVELS_COP[level_id][destination[0]][destination[1]] = level_gen.BOX
        	
        	# Converts it to a successful box if it lands on red
        	load_successful(level_id)
        	
        	# (If the player faces the wall, if the box becomes successful)
        	return False, on_red

    return True, on_red

# If activated, does something based on the action from the class above
def player_action(
    level_id: int,
    action: Direction
) -> bool | None:

    for i, row in enumerate(level_gen.LEVELS_COP[level_id]):
        if level_gen.PLAYER in row:
            player_idx = 0

            # Checks where the player is as well as check if the player goes left or right
            for idx, col in enumerate(row):
                if level_gen.PLAYER == col:
                    player_idx = idx

            on_red = _entity_on_red(level_id, (i, player_idx))
            
            if action == Direction.UNDO:
                level_gen.LEVELS_COP = copy.deepcopy(level_gen.LEVELS_ORG)
                return None
                
            x, y = action.value
            
            player_cord = (
            	i,
            	player_idx
            )
            
            destination = (
            	i + 1 * x,
            	player_idx + 1 * y
            )
            
            if not level_gen.LEVELS_COP[level_id][destination[0]][destination[1]] == level_gen.WALL:
            	
            	faces_wall = False
            	successful_box = False
            	
            	if level_gen.LEVELS_COP[level_id][destination[0]][destination[1]] in (level_gen.BOX, level_gen.SUCCESSFUL_BOX):
            		faces_wall, successful_box = _upd_box(level_id, action, player_idx, i)
            	
            	if not faces_wall:
            		level_gen.LEVELS_COP[level_id][player_cord[0]][player_cord[1]] = level_gen.SPACE if not on_red else level_gen.RED_POINT
            		
            		level_gen.LEVELS_COP[level_id][destination[0]][destination[1]] = level_gen.PLAYER
            		
            	return successful_box


def load_successful(
	level_id: int
):
	for x, y in level_gen.LEVELS_REDS[level_id]:
		if level_gen.LEVELS_COP[level_id][x][y] == level_gen.BOX:
			level_gen.LEVELS_COP[level_id][x][y] = level_gen.SUCCESSFUL_BOX