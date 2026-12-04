from enum import StrEnum


class CommentGuidanceKind(StrEnum):
    ISSUE_COMMENT = "ISSUE_COMMENT"
    REVIEW = "REVIEW"
    REVIEW_COMMENT = "REVIEW_COMMENT"

    def __str__(self) -> str:
        return str(self.value)
