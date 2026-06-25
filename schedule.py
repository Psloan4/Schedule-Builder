import random
import csv
import copy

class Speaker:
    def __init__(self, name: str, gender, past_cospeakers=[]):
        self.name = name
        self.past_cospeakers = copy.deepcopy(past_cospeakers)
        self.gender = gender

class Cell:
    def __init__(self, potential_speakers):
        self.speaker1 = None
        self.speaker2 = None
        self.speaker1_domain = copy.deepcopy(potential_speakers)
        self.speaker2_domain = copy.deepcopy(potential_speakers)

    def copy_from(self, other):
        self.speaker1 = other.speaker1
        self.speaker2 = other.speaker2
        self.speaker1_domain = copy.deepcopy(other.speaker1_domain)
        self.speaker2_domain = copy.deepcopy(other.speaker2_domain)
    
    def set_speaker_value(self, speaker_type, value):
        if speaker_type == 'speaker1':
            self.speaker1 = value
            self.speaker1_domain = []
        else:
            self.speaker2 = value
            self.speaker2_domain = []  

    def remove_from_domain(self, speaker_type, value, check_type):
        count = 0
        if speaker_type == 'speaker1':
            if value in self.speaker1_domain:
                if check_type != 'count':
                    self.speaker1_domain.remove(value)
                else:
                    count += 1
        elif speaker_type == 'speaker2':
            if value in self.speaker2_domain:
                if check_type != 'count':
                    self.speaker2_domain.remove(value)
                else:
                    count += 1
        if check_type == 'count':
            return count
        return self.is_valid()

    def remove_list_from_domain(self, list, speaker_type, check_type):
        count = 0
        if speaker_type == 'speaker1':
            for speaker in list:
                if speaker in self.speaker1_domain:
                    if check_type != 'count':
                        self.speaker1_domain.remove(speaker)
                    else:
                        count += 1
        else:
            for speaker in list:
                if speaker in self.speaker2_domain:
                    if check_type != 'count':
                        self.speaker2_domain.remove(speaker)
                    else:
                        count += 1
        if check_type == 'count':
            return count
        return self.is_valid()

    def is_valid(self):
        speaker1_valid = not (len(self.speaker1_domain) <= 0 and self.speaker1 == None)
        speaker2_valid = not (len(self.speaker2_domain) <= 0 and self.speaker2 == None)
        return speaker1_valid and speaker2_valid

    def get_domain_size(self, speaker_type):
        if speaker_type == 'speaker1':
            return len(self.speaker1_domain)
        return len(self.speaker2_domain)
    
    def get_domain(self, speaker_type):
        if speaker_type == 'speaker1':
            return self.speaker1_domain
        return self.speaker2_domain

class Schedule:

    def __init__(self, potential_speakers, previous_values=None):
        self.total_cycles = 12
        self.total_wards = 6
        self.space_between_wards = 9
        speaker_names = [speaker.name for speaker in potential_speakers]
        self.layout = [[Cell(speaker_names) for _ in range(self.total_cycles)] for _ in range(self.total_wards)]
        self.speaker_map = {}
        for speaker in potential_speakers:
            self.speaker_map[speaker.name] = speaker

    def print_layout(self):
        ward_array = ["1st Ward", "2nd Ward", "3rd Ward", "10th Ward", "26th Ward", "HSA Ward"]
        lengthener = 12
        print("\n\t      ", end='')
        for cycle in range(self.total_cycles):
            if cycle == 6:
                print(f"Cycle 7 (start)        ", end='')
            else:
                print(f"Cycle {cycle+1:<{4+lengthener}}", end='')
        print("")
        print("___________", end="")
        for cycle in range(self.total_cycles):
            for i in range(10 + lengthener):
                print("_", end="")
        print("")
        for ward in range(self.total_wards):
            # Print header for Ward
            print(f"{ward_array[ward]:<13}", end='|')
            for cycle in range(self.total_cycles):
                print(f"{str(self.layout[ward][cycle].speaker1):<{10+lengthener}}", end='')
            print("")  # Move to the next line

            # Print secondary information
            print("\t     ", end='|')  # Add offset for alignment
            for cycle in range(self.total_cycles):
                print(f"{str(self.layout[ward][cycle].speaker2):<{10+lengthener}}", end='')
            print("\n\t     ", end='|\n')  # Move to the next line

    def write_to_csv(self):
        ward_array = ["1st Ward", "2nd Ward", "3rd Ward", "10th Ward", "26th Ward", "HSA Ward"]
        with open("output.csv", "w", newline="") as file:
            fieldnames = [""]
            fieldnames += [f"Cycle {i}" for i in range(1, 13)]
            writer = csv.DictWriter(file, fieldnames=fieldnames)

            writer.writeheader()
            for ward in range(self.total_wards):
                # Add speaker 1
                new_row = {"": ward_array[ward]}
                for cycle in range(self.total_cycles):
                    new_row["Cycle "+str(cycle+1)] = self.layout[ward][cycle].speaker1
                writer.writerow(new_row)
                # Add speaker 2
                new_row = {}
                for cycle in range(self.total_cycles):
                    new_row["Cycle "+str(cycle+1)] = self.layout[ward][cycle].speaker2
                writer.writerow(new_row)
                # Add spacer
                writer.writerow({})
            


    def copy_layout_from(self, other):
        for ward in range(self.total_wards):
            for cycle in range(self.total_cycles):
                self.layout[ward][cycle].copy_from(other.layout[ward][cycle])
        #self.speaker_map = other.speaker_map.copy()
        self.total_cycles = other.total_cycles
        self.total_wards = other.total_wards
        for speaker in other.speaker_map:
            other_speaker = other.speaker_map[speaker]
            self.speaker_map[speaker] = Speaker(other_speaker.name, other_speaker.gender, other_speaker.past_cospeakers)
        

    def get_unassigned_variables(self):
        # print("Beginning function: GET UNASSIGNED VARIABLE")

        unassigned_variables = []
        for ward in range(self.total_wards):
            for cycle in range(self.total_cycles):
                cell = self.layout[ward][cycle]
                if cell.speaker1 == None:
                    unassigned_variables.append([ward, cycle, 'speaker1'])
                if cell.speaker2 == None:
                    unassigned_variables.append([ward, cycle, 'speaker2'])
        # print("Finishing function: GET UNASSIGNED VARIABLE")
        return unassigned_variables

    def is_complete(self):
        # print("Beginning function: IS COMPLETE")

        for ward in range(self.total_wards):
            for cycle in range(self.total_cycles):
                cell = self.layout[ward][cycle]
                if cell.speaker1 == None or cell.speaker2 == None:
                    # print("Finishing function: IS COMPLETE")
                    return False
        # print("Finishing function: IS COMPLETE")
        return True
    
    def forward_check(self, ward, cycle, speaker_type, value, check_type):
        # print("Beginning function: FORWARD CHECK")
        if value not in self.speaker_map: return True
        count = 0
        other_speaker = 'speaker2' if speaker_type == 'speaker1' else 'speaker1'
        # remove from this column and the next
        for this_ward in range(self.total_wards):
            if check_type != 'count':
                if not self.layout[this_ward][cycle].remove_from_domain(speaker_type, value, 'remove'): return False
                if not self.layout[this_ward][cycle].remove_from_domain(other_speaker, value, 'remove'): return False
                if cycle + 1 < self.total_cycles:
                    if not self.layout[this_ward][cycle+1].remove_from_domain(speaker_type, value, 'remove'): return False
                    if not self.layout[this_ward][cycle+1].remove_from_domain(other_speaker, value, 'remove'): return False
                if cycle - 1 >= 0:
                    if not self.layout[this_ward][cycle-1].remove_from_domain(speaker_type, value, 'remove'): return False
                    if not self.layout[this_ward][cycle-1].remove_from_domain(other_speaker, value, 'remove'): return False
            else:
                count += self.layout[this_ward][cycle].remove_from_domain(speaker_type, value, 'count')
                count += self.layout[this_ward][cycle].remove_from_domain(other_speaker, value, 'count')
                if cycle + 1 < self.total_cycles:
                    count += self.layout[this_ward][cycle+1].remove_from_domain(speaker_type, value, 'count')
                    count += self.layout[this_ward][cycle+1].remove_from_domain(other_speaker, value, 'count')
                if cycle - 1 >= 0:
                    count += self.layout[this_ward][cycle-1].remove_from_domain(speaker_type, value, 'count')
                    count += self.layout[this_ward][cycle-1].remove_from_domain(other_speaker, value, 'count')
        # print("Middle function: FORWARD CHECK")
        # remove the same gender from this cell other speaker_type
        speaker_gender = self.speaker_map[value].gender
        other_speaker_domain = self.layout[ward][cycle].get_domain(other_speaker)
        same_gender_list = self.get_same_gender_values(other_speaker_domain, speaker_gender)
        if check_type != 'count':
            if not self.layout[ward][cycle].remove_list_from_domain(same_gender_list, other_speaker, 'remove'): return False
        else:
            count += self.layout[ward][cycle].remove_list_from_domain(same_gender_list, other_speaker, 'count')

        # remove this person as possability for this ward in the future and past
        i = 1
        while i + cycle < self.total_cycles and i <= self.space_between_wards:
            if check_type != 'count':
                if not self.layout[ward][cycle+i].remove_from_domain(speaker_type, value, 'remove'): return False
                if not self.layout[ward][cycle+i].remove_from_domain(other_speaker, value, 'remove'): return False
            else:
                count += self.layout[ward][cycle+i].remove_from_domain(speaker_type, value, 'count')
                count += self.layout[ward][cycle+i].remove_from_domain(other_speaker, value, 'count')
            i += 1
        i = -1
        while i + cycle >= 0 and abs(i) <= self.space_between_wards:
            if check_type != 'count':
                if not self.layout[ward][cycle+i].remove_from_domain(speaker_type, value, 'remove'): return False
                if not self.layout[ward][cycle+i].remove_from_domain(other_speaker, value, 'remove'): return False
            else:
                count += self.layout[ward][cycle+i].remove_from_domain(speaker_type, value, 'count')
                count += self.layout[ward][cycle+i].remove_from_domain(other_speaker, value, 'count')
            i -= 1
        # for this_cycle in range(self.total_cycles):
        #     if check_type != 'count':
        #         if not self.layout[ward][this_cycle].remove_from_domain(speaker_type, value, 'remove'): return False
        #         if not self.layout[ward][this_cycle].remove_from_domain(other_speaker, value, 'remove'): return False
        #     else:
        #         count += self.layout[ward][this_cycle].remove_from_domain(speaker_type, value, 'count')
        #         count += self.layout[ward][this_cycle].remove_from_domain(other_speaker, value, 'count')

        
        # remove past cospeakers
        past_cospeakers = self.speaker_map[value].past_cospeakers
        if check_type != 'count':
            if not self.layout[ward][cycle].remove_list_from_domain(past_cospeakers, other_speaker, 'remove'): return False
        else:
            count += self.layout[ward][cycle].remove_list_from_domain(past_cospeakers, other_speaker, 'count')
        # print("Finishing function: FORWARD CHECK")
        if check_type == 'count':
            return count
        return True
    
    def get_same_gender_values(self, domain, gender):
        same_gender_list = []
        for speaker in domain:
            if self.speaker_map[speaker].gender == gender:
                same_gender_list.append(speaker)
        return same_gender_list

    def set_and_check(self, ward, cycle, value, speaker_type):
        self.layout[ward][cycle].set_speaker_value(speaker_type, value)
        if self.layout[ward][cycle].speaker1 != None and self.layout[ward][cycle].speaker2 != None:
            if self.layout[ward][cycle].speaker1 in self.speaker_map: self.speaker_map[self.layout[ward][cycle].speaker1].past_cospeakers.append(self.layout[ward][cycle].speaker2)
            if self.layout[ward][cycle].speaker2 in self.speaker_map: self.speaker_map[self.layout[ward][cycle].speaker2].past_cospeakers.append(self.layout[ward][cycle].speaker1)
        # schedule_copyself.print_layout()

        return self.forward_check(ward, cycle, speaker_type, value, 'remove')


def select_variable(schedule):
    # print("Beginning function: SELECT VARIABLE")

    unassigned = schedule.get_unassigned_variables()

    minimum_remaining_values = mrv(schedule, unassigned)

    #could add more checks here
    variable_choice = random.choice(minimum_remaining_values)
    # print("Finishing function: SELECT VARIABLE")
    return variable_choice


def mrv(schedule, unassigned):
    # print("Beginning function: MRV")
    smallest_domain = float('inf')
    smallest_domain_variables = []
    for variable in unassigned:
        domain_size = schedule.layout[variable[0]][variable[1]].get_domain_size(variable[2])
        if domain_size < smallest_domain:
            smallest_domain = domain_size
            smallest_domain_variables.clear()
        if domain_size == smallest_domain:
            smallest_domain_variables.append(variable)
    # print("Finishing function: MRV")
    return smallest_domain_variables

def order_values(schedule, ward, cycle, speaker_type, domain):
    unsorted_domain_pairs = []
    for value in domain:
        constraint_value = schedule.forward_check(ward, cycle, speaker_type, value, 'count')
        unsorted_domain_pairs.append((constraint_value, value))
    sorted_domain_pairs = sorted(unsorted_domain_pairs, key=lambda x: x[0], reverse=False)
    return [x[1] for x in sorted_domain_pairs]


def backtracking_search(schedule):

    # 1. Base case, is input [puzzle] solved? If so, return the puzzle. Use is_solved() function
    #    to see if the puzzle is solved.
    if schedule.is_complete():
        return schedule
    
    # 2. Select a variable to assign next ( use select_variable() function, which returns 
    #    ward, cycle, and speaker
    selected_variable = select_variable(schedule)
    # selected_variable = random.choice(schedule.get_unassigned_variables())
    ward = selected_variable[0]
    cycle = selected_variable[1]
    speaker_type = selected_variable[2]

    domain = schedule.layout[ward][cycle].get_domain(speaker_type)
    values = order_values(schedule, ward, cycle, speaker_type, domain)
        # 4. For each value in the ordered list:
    for value in values:
        # print("Starting copy")
        schedule_copy = Schedule([])
        schedule_copy.copy_layout_from(schedule)
        # print("Finished copy")
        
        # schedule_copy.layout[ward][cycle].set_speaker_value(speaker_type, value)
        # if schedule_copy.layout[ward][cycle].speaker1 != None and schedule_copy.layout[ward][cycle].speaker2 != None:
        #     schedule_copy.speaker_map[schedule_copy.layout[ward][cycle].speaker1].past_cospeakers.append(schedule_copy.layout[ward][cycle].speaker2)
        #     schedule_copy.speaker_map[schedule_copy.layout[ward][cycle].speaker2].past_cospeakers.append(schedule_copy.layout[ward][cycle].speaker1)
        schedule_copy.print_layout()

        # is_valid = schedule_copy.forward_check(ward, cycle, speaker_type, value, 'remove')
        is_valid = schedule_copy.set_and_check(ward, cycle, value, speaker_type)

        if is_valid:
            backtracked_search = backtracking_search(schedule_copy)
            if backtracked_search != None:
                return backtracked_search
    return None
        

def main():
    with open("input.txt", "r") as file:  # 'r' mode opens the file for reading
        lines = file.readlines()  # Reads all lines into a list
    # Process each line
    potential_speakers = []
    line_iterator = 0
    if not lines[line_iterator] != "BEGINNING_OF_POTENTIAL_SPEAKERS":
        print("Invalid text input")
        exit(0)
    print("Parsing text...")
    #print(lines)
    line_iterator+=1
    while lines[line_iterator].strip() != "END_OF_POTENTIAL_SPEAKERS":
        
        # print("Line: " + lines[line_iterator])
        parts = lines[line_iterator].split()
        # print(parts)
        if len(parts) < 3:
            print("Invalid text input")
            exit(0)
        speaker_name = parts[0] + " " + parts[1]
        speaker_gender = parts[2]
        potential_speakers.append(Speaker(speaker_name, speaker_gender))
        line_iterator+=1
    
    schedule = Schedule(potential_speakers)

    line_iterator+=3
    ward = 0
    while lines[line_iterator].strip() != "END_OF_FILE":
        seperated_line = lines[line_iterator].split(':')
        speaker_values = seperated_line[1].split(';')
        for cycle in range(6):
            speakers = speaker_values[cycle].split(',')
            # schedule.layout[ward][cycle].set_speaker_value('speaker1', speakers[0].strip())
            # schedule.layout[ward][cycle].set_speaker_value('speaker2', speakers[1].strip()) #bug probably here

            is_valid = schedule.set_and_check(ward, cycle, speakers[0].strip(), 'speaker1')
            is_valid = is_valid and schedule.set_and_check(ward, cycle, speakers[1].strip(), 'speaker2')
            if not is_valid:
                print("no valid solution from begin")
                exit(0)
        line_iterator += 1
        ward += 1
    # schedule.print_layout()
    complete_schedule = backtracking_search(schedule)
    if complete_schedule == None:
        print("No possible schedule that meets constraints")
    else:
        complete_schedule.print_layout()
        complete_schedule.write_to_csv()

if __name__ == "__main__":
    main()
