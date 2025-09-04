import random

def assasin_game():
    Koban = 0
    lives = 3
    weapons_1 = ['kunai', 'katana',]
    target = ['Takeda Harumitsu(enemy general)', 'Matsumoto Kiyohide(Daimyo)', 'Fujimoto Masanori(politician)', 'Kurokawa Renji(rival ninja)']
    rewards = {
    'Takeda Harumitsu(enemy general)': 3,
    'Matsumoto Kiyohide(Daimyo)': 5,
    'Fujimoto Masanori(politician)': 2,
    'Kurokawa Renji(rival ninja)': 4
    }


    chosen_target = random.choice(target)
    chosen_reward = rewards[chosen_target]
    while lives > 0:
        chosen_target = random.choice(target)
        chosen_reward = rewards[chosen_target]
        

        print(f"welcome again, assasin.")
        print(f"Today u r assined to assasinate {chosen_target}. ur reward is  {chosen_reward} Koban")
    

        
        chosen_weapon = input(f"what is ur weapon of choice({weapons_1}): ").lower()
        if chosen_weapon == 'kunai':
            action_1 = input("do u want to throw it or stab with it(throw/stab): ").lower()
            success_rate = random.randint(1, 10)
            if action_1 == 'throw':
                if success_rate > 6:
                    Koban += chosen_reward
                    print(f"u successfully assassinated {chosen_target} with a thrown kunai. u r a legend. u earned {chosen_reward} Koban")
                else:
                    print(f"u missed the throw and got caught.")
                    action_2 = input("do u want to fight or run(fight/run): ").lower()
                    if action_2 == 'run':
                        if success_rate > 5:
                            print(f"u successfully escaped from {chosen_target}. u r a legend")
                        else:
                            print(f"u failed to escape and got caught.")
                            lives -= 1
                            
                    else:
                        if success_rate > 8:
                            print(f"u successfully defeated {chosen_target} in a fight. u r a legend. u earned {chosen_reward} Koban")
                        else:
                            
                            print(f"u failed to defeat {chosen_target} and got killed.")
                            lives -= 1
                            
            if action_1 == 'stab':
                if success_rate > 7:
                    Koban += chosen_reward
                    print(f"u successfully assassinated {chosen_target} with a stabbed kunai. u r a legend. u earned {chosen_reward} Koban")
                else:
                    print(f"u failed to stab {chosen_target} and got killed.")
                    lives -= 1
                    
        if chosen_weapon == 'katana':
            action_3 = input("do u want to assasinate ur target immideatly or challange him to a duel(A/D): ").upper()
            success_rate_2 = random.randint(1, 10)
            if action_3 == 'A':
                if success_rate_2 > 6:
                    Koban += chosen_reward
                    print(f"u successfully assassinated {chosen_target} with a katana. u r a legend.u earned {chosen_reward} Koban")
    
                else:
                    print(f"u failed to assassinate {chosen_target} and got killed.")
                    lives -= 1
                    
            if action_3 == 'D':
                if success_rate_2 > 8:
                    Koban += chosen_reward
                    print(f"u successfully defeated {chosen_target} in a duel. u r a legend. u earned {chosen_reward} Koban")
                else:
                    print(f"u failed to defeat {chosen_target} in a duel and got killed.")
                    lives -= 1
                    
        print(f"u have {lives} lives left and {Koban} Koban.")
        
        if lives > 0:
            replay = input("do u want to take another mission?(yes/no): ").lower()
            if replay != 'yes':
                break
    print(f"game over. u earned a total of {Koban} Koban. goodbye, assasin.")          

    
assasin_game()
