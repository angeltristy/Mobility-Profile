"""
Angel Clarke rlv890 11345050
CMPT 145 02 L14
"""
import LocationNode as LN
class MobilityProfile(object):
    def __init__(self, aList=None):
        """
        Purpose: creates a mobility profile. If no aList is given, profile is set to None
        Pre-condition:
            aList: A list of five strings, showing the sequential locations that the user had visited.
        Post-condition: A mobility profile is created
        Return: None
        """
        if aList is None:
            self.profile = None
        else:
            assert len(aList) == 5, "list is not 5 strings"
            self.profile = LN.LocationNode(aList[0], LN.LocationNode(aList[1], LN.LocationNode(aList[2], LN.LocationNode(aList[3], LN.LocationNode(aList[4])))))

    def create_profile(self, aList):
        """
        Purpose:
            Creates a mobility profile using the given aList
        Pre-conditions:
            aList: A list of five strings, showing the sequential locations that the user had visited.
            aList should only have five locations.
        Post-condition:
            A mobility profile is created
        Return: None
        """
        assert len(aList) == 5, "list is not 5 strings"
        self.profile = LN.LocationNode(aList[0], LN.LocationNode(aList[1], LN.LocationNode(aList[2], LN.LocationNode(aList[3], LN.LocationNode(aList[4])))))

    def compare_profile(self, otherProfile):
        """
        Purpose:
            Compare two mobility profiles. Return True when the two mobility profile as a location matched.
        Pre-conditions:
            otherProfile: Another user's mobility profile for comparison.
            Both self and other profiles must not be None.
        Post-condition:
            None
        Return: True if there is a match, False for otherwise.
        """

        if self.profile.get_current_location() is None or otherProfile.profile.get_current_location() is None:
            return False

        walker = self.profile
        value1 = list()
        while walker is not None:
            value1.append(walker.get_current_location())
            walker = walker.get_next_location()

        walker = otherProfile.profile
        value2 = list()
        while walker is not None:
            value2.append(walker.get_current_location())
            walker = walker.get_next_location()

        for i in range (0, 5):
            if value1[i] == value2[i]:
                return True

        return False
