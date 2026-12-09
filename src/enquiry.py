"""Short enquiry flow shared by service pages (added 9 Dec 2026).
One question per screen, then one WhatsApp message that the visitor sees before sending.
Markup only: the behaviour is in site.js (form[data-steps]) and it reuses the site's form[data-wa] WhatsApp handler.
Nothing is stored on the website. The Zoho form stays as the alternative for visitors without WhatsApp."""

ZOHO = "https://forms.zohopublic.com/siscojobs/form/SiscoDigitalEnquiry/formperma/T2BBSqdFwAe5igKwl7QbdaUx4BQqWco9MJTlLeOM2MM"

NOTE = "<small>This opens WhatsApp with your message written out. You press send there. Nothing is stored on this website.</small>"
ALT = f'<p class="alt-form">Not on WhatsApp? <a href="{ZOHO}" target="_blank" rel="noopener">Use our enquiry form instead</a>. It opens on Zoho Forms, and your answers are saved there so we can reply.</p>'


def pick(name, label, opts, err):
    """A group of large tap targets that fills a hidden input. err is read out if the visitor moves on without choosing."""
    chips = "".join(f'<button type="button" class="opt" data-opt="{o}" aria-pressed="false">{o}</button>' for o in opts)
    return (f'<div class="pick" role="group" aria-label="{label}" data-pick="{name}" data-err="{err}">'
            f'<p class="pick-l">{label}</p><input type="hidden" name="{name}" data-label="{label}"><div class="opts two-col">{chips}</div></div>')


def text(name, label, ph="", req=False, auto="", mode="", value="", err=""):
    a = f' autocomplete="{auto}"' if auto else ""
    m = f' inputmode="{mode}"' if mode else ""
    v = f' value="{value}"' if value else ""
    e = f' data-err="{err}"' if err else ""
    return f'<label>{label}<input type="text" name="{name}" data-label="{label}" placeholder="{ph}"{a}{m}{v}{e}{" required" if req else ""}></label>'


def nav(I, last=False, first=False):
    back = "" if first else '<button type="button" class="btn btn-line" data-back>Back</button>'
    go = f'<button class="btn btn-pri" type="submit">{I["wa"]}Send on WhatsApp</button>' if last else '<button type="button" class="btn btn-pri" data-next>Next</button>'
    return f'<div class="stp-nav">{back}{go}</div>'


def form(I, intro, steps, fid="quote"):
    """steps: list of (legend, inner_html, auto). auto=True moves on as soon as a choice is made (one pick group, nothing else).
    The last step gets the message preview and the send button."""
    n = len(steps)
    fs = ""
    for k, (legend, inner, auto) in enumerate(steps):
        last = k == n - 1
        prev = '<div class="stp-prev"><b>Your WhatsApp message</b><p data-prev></p></div>' if last else ""
        foot = (nav(I, last=True) + NOTE) if last else ("" if auto and k == 0 else nav(I, first=k == 0))
        fs += (f'<fieldset class="stp"{" hidden" if k else ""}{" data-auto" if auto else ""}><legend>{legend}</legend>{inner}{prev}'
               f'<p class="stp-err" role="alert" aria-live="assertive"></p>{foot}</fieldset>')
    return (f'<div id="{fid}" class="quote-top"><form class="form" data-steps data-wa="{intro}" novalidate>'
            f'<div class="stp-top"><span class="stp-n" aria-live="polite">Step 1 of {n}</span><span class="stp-bar"><b></b></span></div>{fs}</form>{ALT}</div>')
