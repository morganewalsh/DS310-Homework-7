from mrjob.job import MRJob
import sys

class problem_3(MRJob):

    def mapper(self, _, line):
        friends_split = line.split(';')
        main_user_id = friends_split[0].split(',')[0]

        if len(friends_split) > 1:
            #friends list is split on commas and then counted for length of list
            friends_list = friends_split[1].split(',')
            friend_count = len(friends_list)
        else:
            friend_count = 0
        yield None, (friend_count, main_user_id)
        
    def reducer(self, _, list_of_friend_counts):
        yield max(list_of_friend_counts)

if __name__ == '__main__':
    problem_3.run()