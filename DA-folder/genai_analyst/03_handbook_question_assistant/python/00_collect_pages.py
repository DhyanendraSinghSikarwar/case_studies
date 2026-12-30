"""Step 0, already done. Copies 20 pages of the public TTS Handbook and cleans them.
First: git clone --depth 1 https://github.com/GSA-TTS/handbook     then: python python/00_collect_pages.py path/to/handbook"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
source = Path(sys.argv[1]) / "pages"
PAGES = """travel-and-leave/advanced-sick-leave travel-and-leave/fmla travel-and-leave/going-out-of-office travel-and-leave/leave
travel-and-leave/overtime travel-and-leave/paid-parental-leave travel-and-leave/voluntary-leave-transfer-program
travel-and-leave/travel-and-leave-policies/moving travel-and-leave/travel-and-leave-policies/travel-guide-3-travel
travel-and-leave/travel-and-leave-policies/travel-guide-4-reimbursement travel-and-leave/travel-and-leave-policies/travel-guide-faq
travel-and-leave/travel-and-leave-policies/unofficial-foreign-travel travel-and-leave/travel-and-leave-policies/working-while-traveling
general-information-and-resources/employee-resources-policies/employment-verification
general-information-and-resources/employee-resources-policies/transit-benefit
general-information-and-resources/employee-resources-policies/veterans-service-members
general-information-and-resources/employee-resources-policies/work-schedules
getting-started/equipment performance-management/index training-and-development/conferences-events-training""".split()


def clean(text):
    head, body = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S).groups()
    title = re.search(r"^title:\s*(.+)$", head, re.M).group(1).strip("'\" ")
    body = re.sub(r"<!--.*?-->", "", body, flags=re.S)
    body = re.sub(r"\{% slack_channel \"#?([\w-]+)\".*?%\}", r"the \1 Slack channel", body)
    body = re.sub(r"\{%.*?%\}", "", body, flags=re.S)                        # page building commands
    body = re.sub(r"!?\[((?:[^\[\]]|\[[^\]]*\])*)\]\((?:[^()]|\([^)]*\))*\)", r"\1", body)   # keep the words of a link, drop the address
    body = re.sub(r"<[^>\n]+>", "", body)
    body = re.sub(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+", "[email]", body)          # no addresses of people
    body = re.sub(r"email to Alexandra\s+Sabbers", "email to the coordinator", body)
    body = re.sub(r"- (10x|cloud\.gov|login\.gov|Centers of Excellence): .*", r"- \1: [name]", body)
    return title, re.sub(r"\n{3,}", "\n\n", body.replace("\\-", "-").replace("\\+", "+").replace("\\=", "=")).strip()


out = ROOT / "data/pages"
for number, page in enumerate(PAGES, 1):
    title, body = clean((source / f"{page}.md").read_text(encoding="utf-8"))
    (out / f"{number:02d}_{page.split('/')[-1]}.md").write_text(f"# {title}\n\n{body}\n", encoding="utf-8")
print(len(PAGES), "pages")
