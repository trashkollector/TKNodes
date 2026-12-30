from . import tknodes, misc, speakers, audioChunker, utilnodes,  MultiImagePrompt, tk_frame_nodes


NODE_CLASS_MAPPINGS = {
    "TKPromptEnhanced": tknodes.TKPromptEnhanced,
    "TKVideoUserInputs": tknodes.TKVideoUserInputs,
    "TKVideoUserInputsV2": tknodes.TKVideoUserInputsV2,
    "TKPhotoUserInputs": tknodes.TKPhotoUserInputs,
    "TKVideoUserInputsBasic": tknodes.TKVideoUserInputsBasic,
    "TKVideoAudioFuse": misc.TKVideoAudioFuse,
    "TKAudioFuse": misc.TKAudioFuse,
    "TKAudioUnwrap": misc.TKAudioUnwrap,
    "TKSmartAudioChunker": audioChunker.TKSmartAudioChunker,
    "TKSmartVideoChunker": audioChunker.TKSmartVideoChunker,
    "TKPrintValueToLog": misc.TKPrintValueToLog,
    "TKMergeAudioList": misc.TKMergeAudioList,
    "TKSpeakerAudioTrackExtractor" : speakers.TKSpeakerAudioTrackExtractor,
    "TKLocateSpeakersUsingSilenceBreaks" : speakers.TKLocateSpeakersUsingSilenceBreaks,
    "TKTotalTracksInAudio" : speakers.TKTotalTracksInAudio,
    "TKSpeakerDataFromTrack" : speakers.TKSpeakerDataFromTrack,
    "TKTrimImageOverlap": audioChunker.TKTrimImageOverlap,
    "TKCalcLTXFrames":    audioChunker.TKCalcLTXFrames,
    "TKTrimAudioWithBooleans": speakers.TKTrimAudioWithBooleans,
    "TKAudioSpeakerTalkTime": speakers.TKAudioSpeakerTalkTime,
    "TKFadeInVideo": tknodes.TKFadeInVideo,
    "TKCrossDissolve": tknodes.TKCrossDissolve,
    "TKPromptLooper": audioChunker.TKPromptLooper,  
    "TKTrimFrames": tknodes.TKTrimFrames,

    "TKSnapFrames" : utilnodes.TKSnapFrames,
    "TKAudioToFPSMatcher" : utilnodes.TKAudioToFPSMatcher,
    "TKMultiImagePrompt": MultiImagePrompt.TKMultiImagePrompt,
    "TKMultiImageSelect": MultiImagePrompt.TKMultiImageSelect,
    "TKMultiPrompt": MultiImagePrompt.TKMultiPrompt,
    "TKPromptLooperAdv": audioChunker.TKPromptLooperAdv,
    
    "TKTransitionDetector": utilnodes.TKTransitionDetector,
    "TKTransitionDetectorChunk": utilnodes.TKTransitionDetectorChunk,
    "TKTransitionScenesCount": utilnodes.TKTransitionScenesCount,

    "TKLargeVideoChunker": tknodes.TKLargeVideoChunker,
    "TKGetFilenamesInFolder" : utilnodes.TKGetFilenamesInFolder,
    "TKLoadImageFromFileList" : utilnodes.TKLoadImageFromFileList,
    "TKSessionCounter" : utilnodes.TKSessionCounter,

    "TKCalcModelFrames": tk_frame_nodes.TKCalcModelFrames,
    "TKTrimToPlan": tk_frame_nodes.TKTrimToPlan,
    "TKAudioSliceFrames": tk_frame_nodes.TKAudioSliceFrames,
    "TKSmartAudioChunkerBuildPlan": audioChunker.TKSmartAudioChunkerBuildPlan,
    "TKSmartAudioGetChunkFromPlan": audioChunker.TKSmartAudioGetChunkFromPlan,
    "TKLockCameraPrompt": utilnodes.TKLockCameraPrompt,
    
}



# A dictionary that contains the friendly/humanly readable titles for the nodes
NODE_DISPLAY_NAME_MAPPINGS = {
    "TKLockCameraPrompt": "Add Camera Lock to Prompt",
    "TKSessionCounter" : "Session counter ",
    "TKGetFilenamesInFolder" : "Get file names in folder",
    "TKLargeVideoChunker": "Large Video Chunker",
    "TKLoadImageFromFileList" : "Load image from filenames at Index",
    "TKCalcModelFrames": "Calc Model Frames",
    "TKTrimToPlan": "Chunker - Trim To Plan",
    "TKAudioSliceFrames": "Chunker - Audio Slice (Frames)",

    "TKSmartAudioChunkerBuildPlan": "Chunker - Build Plan",
    "TKSmartAudioGetChunkFromPlan": "Chunker - Get Chunk From Plan",

    "TKTransitionDetector": "Video Transition Detector",
    "TKTransitionDetectorChunk": "Scene Detection - Get Video Chunk at index",
    "TKTransitionScenesCount": "Scene Detection - Get Total Transitions",
     
     "TKPromptEnhanced": "Enhanced Prompt with camera descriptives",
     "TKTrimAudioWithBooleans": "Trim Audio (Booleans)",
     "TKCalcLTXFrames":    "Calculate LTX Frames ",
     "TKVideoUserInputs": "Video User Inputs",
     "TKVideoUserInputsV2": "Video User Inputs - V2",
     "TKPhotoUserInputs": "GUI - Photo User Inputs",
     "TKVideoUserInputsBasic": "Video User Inputs Basic",
     "TKVideoAudioFuse": "Video Audio Fuse",
     "TKAudioFuse": "Audio Merge/Fuse",
     "TKSmartAudioChunker": "Smart Audio Chunker",
     "TKSmartVideoChunker": "Smart Video Chunker",
     "TKSimpleVideoChunker":"Simple Video Chunker",
     "TKAudioUnwrap": "Audio → Waveform Tensor",
     "TKPrintValueToLog": "Print Value to log",
     "TKSpeakerAudioTrackExtractor": "Extract nTh Audio track",
     "TKMergeAudioList": "Merge audio list to master audio",
     "TKTotalTracksInAudio": "User supplied tracks",
     "TKLocateSpeakersUsingSilenceBreaks": "Identify Speakers using Silence Breaks",
     "TKTrimImageOverlap": "Trim Padding used for Smooth Transition",
     "TKSpeakerDataFromTrack" : "Get a Track details from Track",
     "TKAudioSpeakerTalkTime": "Speaker Talk Times",
     "TKFadeInVideo": "Fade in Video",
     "TKPromptLooper": "Prompt Looper",
     "TKCrossDissolve":"Cross Dissolve Effect",
     "TKTrimFrames": "Trim Frames and Audio",

     "TKSnapFrames" : "Snap Frames to boundry rules",
     "TKAudioToFPSMatcher" :"Resample Audio for new FPS",
     "TKMultiImagePrompt": "Multi Image + Prompt",
     "TKPromptLooperAdv": "Prompt Looper Advanced",
     "TKMultiImageSelect": "Multi Image Select",
     "TKMultiPrompt": "Multi Prompt",

}




WEB_DIRECTORY = "./js"

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS", "WEB_DIRECTORY"]
