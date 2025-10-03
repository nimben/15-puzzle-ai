import random

class Puzzle15:
    def __init__(self):
        self.board=[[4*i+j+1 for j in range(4)]for i in range(4)]
        self.board[3][3]=0
        self.pos={self.board[i][j]:(i,j) for i in range(4) for j in range(4)}
        self.shuffle()

    def shuffle(self,moves=1000):
        directions=['w','a','s','d']
        for _ in range(moves):
          self.move(random.choice(directions),allow_invalid=True)
    
    def print_board(self):
        for row in self.board:
            print(" ".join(f"{x:2}" if x!= 0 else "  " for x in row))
        print()
        
    def move(self,direction,allow_invalid=False):
        if direction in ['w','a','s','d']:
            self.move_blank(direction,allow_invalid)
        else:
            if not direction.isdigit():
                if not allow_invalid:
                    print("Invalid I/P")
                return
            tile=int(direction)
            if 1<= tile <= 15:
                self.move_tile(tile,allow_invalid)
            else:
                if not allow_invalid:
                    print("Invalid tile")
                    
    def move_blank(self,direction,allow_invalid):
        bi,bj=self.pos[0]
        delta={'w':(-1,0),'s':(1,0),'a':(0,-1),'d':(0,1)}
        
        if direction in delta:
            di,dj=delta[direction]
            ni,nj=bi+di,bj+dj
            if 0<=ni<4 and 0<=nj<4:
                self.swap((bi,bj),(ni,nj))
            elif not allow_invalid:
                print("Invalid move") 
                
    def move_tile(self,tile,allow_invalid): 
        ti,tj=self.pos[tile]
        bi,bj=self.pos[0]
        if abs(ti-bi) + abs(tj-bj) == 1:
            self.swap((ti,tj),(bi,bj))
        elif not allow_invalid:
            print("Tile not adjacent to blank")
            
    def swap(self,pos1,pos2):
        i1,j1=pos1
        i2,j2=pos2
        v1,v2=self.board[i1][j1], self.board[i2][j2]
        self.board[i1][j1], self.board[i2][j2]= v2,v1
        self.pos[v1], self.pos[v2] =(i2,j2),(i1,j1)
        
    def solved(self):
        expected=1
        for i in range(4):
            for j in range(4):
                if (i,j) == (3,3):
                    if self.board[i][j] != 0:
                        return False
                elif self.board[i][j] != expected:
                    return False
                expected+=1
            return True
        
    def main():
        puzzle=Puzzle15() 
        print("Welcome to 15 Puzzle! Use w/a/s/d or tile number. q to quit.\n")
        
        while True:
            puzzle.print_board()
            if puzzle.solved():
                print("🎉 You solved it!")
                break
            move=input("Move: ").strip().lower()
            if move == 'q' :
                print("Bye!")
                break
            puzzle.move(move)
  
if __name__ == "__main__":
    Puzzle15.main()              
        
         
        
    
