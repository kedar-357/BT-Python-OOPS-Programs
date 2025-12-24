class RoleBuilder:
    """
    Private data member
    """
    ROLES = ["UNDEFINED", "DEVELOPER", "TEST_ENGINEER", "SR_DEVELOPER", "DESIGNER"]

    """
    Method to get role description for a given role id
    """
    @staticmethod
    def get_role_description(role_id: int) -> str:
        # role_id must be between 1 and 4; otherwise UNDEFINED
        if 1 <= role_id <= 4:
            return RoleBuilder.ROLES[role_id]
        return "UNDEFINED"
