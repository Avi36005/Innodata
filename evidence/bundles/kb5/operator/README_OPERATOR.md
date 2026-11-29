# Blind evaluation bundle kb5

You are collecting model replies. You do not need to write code.

There are 18 image requests and 6 text-only requests for each model slot.

For each numbered item, in order:

1. Start a **fresh chat** (new conversation, no memory/project files, no custom instructions; turn off
   unrelated tools such as web search if the interface allows, and note their state).
2. For an image item: attach `items/NN_q-xxxxxx.png`, then paste the whole text of
   `items/NN_q-xxxxxx.prompt.txt` exactly. For a text-only item: paste the `.prompt.txt` only.
3. Send once. Do not add hints, do not say whether it was right, do not ask follow-up questions,
   and do not regenerate to get a better answer.
4. Copy the **complete** reply unchanged into `responses/<SLOT>/NN_q-xxxxxx.reply.txt`.
   If the model returned nothing, write `<<EMPTY>>`. If the interface failed before any reply, write
   `<<INTERFACE_ERROR>> short description`.
5. Fill in `responses/<SLOT>/RUN_INFO.txt`: the model label exactly as the interface shows it, the
   interface (e.g. chatgpt.com web), the date and time you started and finished, and any settings
   you could see (e.g. a "thinking" toggle).

If you are interrupted, simply continue with the next empty reply file later; filled files are kept.
When done, return the `responses/` folder. Import and scoring are one command:

    ofactory import-replies --bundle kb5 --slot <SLOT> --model-label "<label>" --interface "<interface>"
