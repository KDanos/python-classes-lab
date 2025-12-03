class Game():
    def __init__(self):
        self.turn = 'X'
        self.tie = False
        self.winner = None
        self.board = {
            'a1': None, 'b1': None, 'c1': None, 
            'a2': None, 'b2': None, 'c2': None,
            'a3': None, 'b3': None, 'c3': None,
        }
        self.all_positions = [key for key in self.board.keys()]
        self.winning_combos= [
            ['a1', 'a2', 'a3'],
            ['b1', 'b2', 'b3'],
            ['c1', 'c2', 'c3'],
            ['a1', 'b1', 'c1'],
            ['a2', 'b2', 'c2'],
            ['a3', 'b3', 'c3'],
            ['a1', 'b2', 'c3'],
            ['a3', 'b2', 'c1'],

        ]
        
    def play_game(self): 
        print ('We have started the game')

    def print_board (self): 
        b= self.board
        print (f"""
            A   B   C
        1)  {b['a1'] or ' '} | {b['b1'] or ' '} | {b['c1'] or ' '}
           ------------
        2)  {b['a2'] or ' '} | {b['b2'] or ' '} | {b['c2'] or ' '}
           ------------
        3)  {b['a3'] or ' '} | {b['b3'] or ' '} | {b['c3'] or ' '} 
        """)

    # def print_message(self):
    #     if self.tie: 
    #         print ("Tie game!")
    #     elif self.winner: 
    #         print (f'{self.winner} wins the game!')
    #     else:
    #         print (f'It\'s player {self.turn}\' turn!')

    def render (self):
        self.print_board()

    def check_for_winner(self): 
        for combo in self.winning_combos:
            if not self.board[combo[0]]==None and self.board[combo[0]] == self.board[combo[1]] and self.board[combo[1]] == self.board[combo[2]]:
                self.winner = self.board[combo[0]]
                print (f'Well done {self.winner}, you win 🥳🥳🥳🥳')
 
    
    def check_for_tie (self):
        if None in self.board.values():
            print ('No tie')
            self.change_turn()
            print('')
            print (f'Player {self.turn} goes next')
        else: 
            self.tie = True
            print('===========================')
            print ('Game is a tie!')
            print('===========================')
    
    def change_turn (self):
        if self.turn == "X": 
            self.turn = 'O'
        else: 
            self.turn = 'X' 

    def get_move(self):
        while True:
            self.render()
            move = input (f'Player {self.turn}, please enter a valid move (example: A1): ').lower() or 'b2'     
            if not move in self.all_positions:
                print (' ')
                print ('===========================')
                print(f"{move} is not a valid entry.")
                print ('===========================')
            elif self.board[move]:
                print (' ')
                print (f'======================================================')
                print (f'Board location {move} is already taken by {self.board[move]}')
                print (f'======================================================')
            else: 
                self.board[move]=self.turn
                print (f'You have chosen to play in {move}')  
                self.render()

                self.check_for_winner()
                if self.winner:
                    break
                
                self.check_for_tie()
                if self.tie: 
                    break
                

    


my_game = Game()
my_game.get_move()
