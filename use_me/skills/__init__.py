from typing import TYPE_CHECKING

from use_me.skills.use_me import skill_text as use_me_skill_text

__all__ = ['use_me_skill_text']


if not TYPE_CHECKING:  # pyright would accept any name imported from here
	from use_me.legacy import removed_names

	__getattr__ = removed_names(__name__)  # a 0.x name raises the removed error naming its 1.0 answer
