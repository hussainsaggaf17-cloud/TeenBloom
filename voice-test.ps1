param(
    [switch]$ListVoices,
    [string]$Voice
)

$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Speech
$speaker = New-Object System.Speech.Synthesis.SpeechSynthesizer

try {
    if ($ListVoices) {
        $speaker.GetInstalledVoices() |
            Where-Object Enabled |
            ForEach-Object { $_.VoiceInfo.Name }
        return
    }

    if ($Voice) {
        $speaker.SelectVoice($Voice)
    }

    Write-Output "Testing Windows voice $($speaker.Voice.Name)"
    $speaker.SetOutputToDefaultAudioDevice()
    $speaker.Speak('JARV-E online. Ready to help.')
    $speaker.Speak('Place the resistor on the breadboard. Then connect the long leg of the L E D to the resistor.')
    $speaker.Speak('Say next when you are ready to continue.')
}
finally {
    $speaker.Dispose()
}
